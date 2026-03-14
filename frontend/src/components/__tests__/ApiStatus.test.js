/**
 * Tests for the ApiStatus component.
 *
 * Run from the frontend/ directory:
 *   npm test
 */
import { describe, it, expect, vi, beforeEach } from 'vitest'
import { mount, flushPromises } from '@vue/test-utils'
import ApiStatus from '../ApiStatus.vue'
import axios from 'axios'

vi.mock('axios')

const DJANGO_OK = {
  data: { status: 'ok', service: 'django', database: 'connected', version: '0.1.0' },
}
const FASTAPI_OK = {
  data: { message: 'pong', service: 'fastapi', version: '0.1.0' },
}

describe('ApiStatus', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  // ─── Rendering ─────────────────────────────────────────────────────────────

  it('renders Django and FastAPI service cards', () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    expect(wrapper.text()).toContain('Django API')
    expect(wrapper.text()).toContain('FastAPI Service')
  })

  it('renders the refresh button', () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    expect(wrapper.find('.refresh-btn').exists()).toBe(true)
  })

  it('shows the correct endpoint labels', () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    expect(wrapper.text()).toContain('GET /health/')
    expect(wrapper.text()).toContain('GET /api/ping')
  })

  // ─── Loading state ─────────────────────────────────────────────────────────

  it('disables the refresh button while loading', async () => {
    // Never resolves — keeps the component in loading state
    axios.get.mockImplementation(() => new Promise(() => {}))
    const wrapper = mount(ApiStatus)
    await wrapper.vm.$nextTick()
    expect(wrapper.find('.refresh-btn').attributes('disabled')).toBeDefined()
  })

  it('shows "Checking…" text on the button while loading', async () => {
    axios.get.mockImplementation(() => new Promise(() => {}))
    const wrapper = mount(ApiStatus)
    await wrapper.vm.$nextTick()
    expect(wrapper.find('.refresh-btn').text()).toContain('Checking')
  })

  // ─── Online state ──────────────────────────────────────────────────────────

  it('sets django state to online on success', async () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    await flushPromises()
    expect(wrapper.vm.django.state).toBe('online')
  })

  it('sets fastapi state to online on success', async () => {
    axios.get.mockResolvedValue(FASTAPI_OK)
    const wrapper = mount(ApiStatus)
    await flushPromises()
    expect(wrapper.vm.fastapi.state).toBe('online')
  })

  it('displays the response JSON when online', async () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    await flushPromises()
    const pre = wrapper.find('pre.response')
    expect(pre.exists()).toBe(true)
    expect(pre.text()).toContain('"status": "ok"')
  })

  it('shows last-checked timestamp after a successful check', async () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    await flushPromises()
    expect(wrapper.find('.last-checked').exists()).toBe(true)
  })

  it('enables the refresh button after loading completes', async () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    await flushPromises()
    expect(wrapper.find('.refresh-btn').attributes('disabled')).toBeUndefined()
  })

  // ─── Offline state ─────────────────────────────────────────────────────────

  it('sets django state to offline on network error', async () => {
    axios.get.mockRejectedValue(new Error('Network Error'))
    const wrapper = mount(ApiStatus)
    await flushPromises()
    expect(wrapper.vm.django.state).toBe('offline')
  })

  it('sets fastapi state to offline on network error', async () => {
    axios.get.mockRejectedValue(new Error('Network Error'))
    const wrapper = mount(ApiStatus)
    await flushPromises()
    expect(wrapper.vm.fastapi.state).toBe('offline')
  })

  it('displays the error message when offline', async () => {
    axios.get.mockRejectedValue(new Error('connect ECONNREFUSED'))
    const wrapper = mount(ApiStatus)
    await flushPromises()
    const errorMsg = wrapper.find('.error-msg')
    expect(errorMsg.exists()).toBe(true)
    expect(errorMsg.text()).toContain('connect ECONNREFUSED')
  })

  // ─── Refresh interaction ───────────────────────────────────────────────────

  it('calls axios.get again when Refresh is clicked', async () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    await flushPromises()
    const callsBefore = axios.get.mock.calls.length
    await wrapper.find('.refresh-btn').trigger('click')
    await flushPromises()
    expect(axios.get.mock.calls.length).toBeGreaterThan(callsBefore)
  })

  // ─── Helper methods ────────────────────────────────────────────────────────

  it('stateLabel returns correct labels for all states', () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    expect(wrapper.vm.stateLabel('idle')).toBe('Idle')
    expect(wrapper.vm.stateLabel('loading')).toBe('Checking…')
    expect(wrapper.vm.stateLabel('online')).toBe('Online')
    expect(wrapper.vm.stateLabel('offline')).toBe('Offline')
  })

  it('fmt pretty-prints JSON with 2-space indentation', () => {
    axios.get.mockResolvedValue(DJANGO_OK)
    const wrapper = mount(ApiStatus)
    const input = { key: 'value', num: 42 }
    expect(wrapper.vm.fmt(input)).toBe(JSON.stringify(input, null, 2))
  })
})
