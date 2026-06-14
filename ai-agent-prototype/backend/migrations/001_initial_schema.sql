# Struktur Database untuk Modul Training dan SOP

## Tables

### 1. training_modules
```sql
CREATE TABLE training_modules (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    category VARCHAR(50),  -- workflow, sistem, sop
    content TEXT,
    file_path VARCHAR(255),
    file_type VARCHAR(20),  -- pdf, docx, pptx
    status VARCHAR(20) DEFAULT 'active',  -- active, inactive, archived
    version VARCHAR(20) DEFAULT '1.0',
    author VARCHAR(255),
    tags TEXT[],  -- Array of tags
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    embedding VECTOR(1536)  -- OpenAI embedding
);

CREATE INDEX idx_category ON training_modules(category);
CREATE INDEX idx_status ON training_modules(status);
CREATE INDEX idx_embedding ON training_modules USING ivfflat (embedding vector_cosine_ops);
```

### 2. sop_procedures
```sql
CREATE TABLE sop_procedures (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    category VARCHAR(100),
    steps JSONB,  -- Array of step objects
    do_list TEXT[],
    dont_list TEXT[],
    related_modules UUID[],
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    embedding VECTOR(1536)
);

CREATE INDEX idx_sop_category ON sop_procedures(category);
CREATE INDEX idx_sop_embedding ON sop_procedures USING ivfflat (embedding vector_cosine_ops);
```

### 3. chat_history
```sql
CREATE TABLE chat_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id VARCHAR(255),
    question TEXT NOT NULL,
    answer TEXT,
    confidence FLOAT,
    sources JSONB,  -- Referenced modules/sops
    conversation_id UUID,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_user_id ON chat_history(user_id);
CREATE INDEX idx_conversation_id ON chat_history(conversation_id);
```

### 4. users
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255),
    role VARCHAR(50),  -- admin, branch_head, user
    branch_id VARCHAR(100),
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_username ON users(username);
CREATE INDEX idx_email ON users(email);
```

### 5. audit_logs
```sql
CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    action VARCHAR(255),
    resource_type VARCHAR(100),
    resource_id VARCHAR(255),
    changes JSONB,
    ip_address VARCHAR(45),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_user_action ON audit_logs(user_id, action);
CREATE INDEX idx_created_at ON audit_logs(created_at);
```

## Vector Database (Weaviate)

```python
# Schema untuk Weaviate
class_obj = {
    "class": "TrainingModule",
    "description": "Training modules dan dokumentasi",
    "vectorizer": "text2vec-openai",
    "properties": [
        {
            "name": "title",
            "dataType": ["text"],
            "description": "Judul modul"
        },
        {
            "name": "content",
            "dataType": ["text"],
            "description": "Konten modul"
        },
        {
            "name": "category",
            "dataType": ["text"],
            "description": "Kategori"
        },
        {
            "name": "moduleId",
            "dataType": ["string"],
            "description": "ID modul"
        }
    ]
}
```
