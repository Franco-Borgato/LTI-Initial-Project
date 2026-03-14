-- Initial database setup for LTI Project
-- This script runs once when the container is first created.

-- The database and user are already created by Docker environment variables.
-- Add any extensions or initial schema here.

-- Enable UUID extension (useful for primary keys)
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Example: verify connectivity
-- SELECT current_database(), current_user, version();
