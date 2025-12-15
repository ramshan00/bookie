# Data Model: RAG Chatbot

## Overview
This document defines the data models for the RAG Chatbot feature, including entities, relationships, and validation rules.

## Entities

### ChatSession
Represents a conversation session between a user and the chatbot.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | Primary Key, Not Null | Unique identifier for the session |
| created_at | DateTime | Not Null | Timestamp when session was created |
| updated_at | DateTime | Not Null | Timestamp when session was last updated |
| user_id | UUID | Nullable | Optional reference to authenticated user |
| metadata | JSON | Nullable | Additional session metadata (theme, preferences, etc.) |

### ChatMessage
Represents an individual message within a conversation session.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | Primary Key, Not Null | Unique identifier for the message |
| session_id | UUID | Foreign Key, Not Null | Reference to parent ChatSession |
| role | String | Not Null, Enum(user,assistant) | Role of the message sender |
| content | Text | Not Null | The text content of the message |
| timestamp | DateTime | Not Null | When the message was created |
| source_references | JSON | Nullable | References to source documents used |
| metadata | JSON | Nullable | Additional message metadata |

## Relationships

```
ChatSession (1) ←→ (0..n) ChatMessage
```

A ChatSession can have zero or more ChatMessages, while each ChatMessage belongs to exactly one ChatSession.

## Validation Rules

### ChatSession
- `created_at` must be before or equal to `updated_at`
- `user_id` must be a valid UUID if provided
- Session should have a maximum lifetime (e.g., 24 hours of inactivity)

### ChatMessage
- `role` must be either "user" or "assistant"
- `content` must not be empty
- `session_id` must reference an existing ChatSession
- Messages should be ordered by `timestamp`

## State Transitions

### ChatSession
- Active: Session has been created and is ongoing
- Inactive: Session has been idle beyond the timeout period
- Archived: Session has been completed and archived for analytics

## Indexes

### ChatSession
- Index on `user_id` for quick user session lookups
- Index on `updated_at` for session cleanup operations

### ChatMessage
- Index on `session_id` for efficient session message retrieval
- Index on `timestamp` for chronological ordering
- Composite index on (`session_id`, `timestamp`) for session message queries

## Data Flow

1. User initiates a chat session
2. System creates a new ChatSession record
3. User sends a message
4. System creates a ChatMessage record with role="user"
5. System processes the query and generates a response
6. System creates a ChatMessage record with role="assistant"
7. Steps 3-6 repeat for the duration of the session
8. Session may timeout or be explicitly ended
9. Session and messages remain in database for analytics