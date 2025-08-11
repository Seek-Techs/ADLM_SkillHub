# ADLM SkillHub AI/ML Stack Implementation Plan
*A Learning & Collaboration Platform for Construction-Tech Talent in Africa*

## Technology Stack
- **AI/ML**: Python with Hugging Face Transformers, scikit-learn, NLTK, Spacy, LightFM, sentence-transformers
- **Backend**: Django REST Framework
- **Architecture**: Integrated with multi-tenant backend for interns/companies

---

## Phase 1: AI Assistant/Chatbot Foundation
**Duration**: 1 day (Monday, August 11, 2025)

### Tasks for AI Intern:
1. **Project Setup**
   - Create Django project with DRF and AI dependencies (`pip install django djangorestframework nltk transformers torch`).
   - Apply migrations (`python manage.py migrate`) and test with `python manage.py runserver`.
   - Setup basic app structure (`ai_core`) for AI components.

2. **Build Basic Chatbot**
   - Create `data/career_tips.txt` with sample tips (e.g., "- Tip 1: Network with industry professionals.").
   - Implement a rule-based `/chat/` endpoint in `ai_core/views.py`.
   - Configure `urls.py` and test with `http://127.0.0.1:8000/api/chat/?query=career tip`.

3. **Enhance with Pre-Trained Model**
   - Integrate Hugging Face Transformers for zero-shot classification (e.g., `facebook/bart-large-mnli`).
   - Update chatbot to handle career vs. non-career intents.
   - Test with `http://127.0.0.1:8000/api/chat/?query=skill development` and `http://127.0.0.1:8000/api/chat/?query=hello`.

**Deliverables**: Functional chatbot with AI intent recognition

---

## Phase 2: Recommendation Engine Development
**Duration**: 1 day (Tuesday, August 12, 2025)

### Tasks for AI Intern:
1. **Setup Recommendation Engine**
   - Install LightFM (`pip install lightfm`) and verify.
   - Create `ai_core/recommendations.py` with sample user-resource data.
   - Implement a `/recommend/` endpoint in `views.py` and test with `http://127.0.0.1:8000/api/recommend/?user_id=0`.

2. **Enhance Recommendations**
   - Add more sample data (e.g., 10+ user-resource interactions).
   - Test with different `user_id` values (e.g., 1, 2).
   - Innovate: Add hybrid filtering (combine content-based with LightFM using resource metadata).

**Deliverables**: Working recommendation engine with hybrid approach

---

## Phase 3: Natural Language Search Implementation
**Duration**: 1 day (Wednesday, August 13, 2025)

### Tasks for AI Intern:
1. **Setup Search Data**
   - Create `data/community_questions.txt` with sample questions (e.g., "How to learn BIM?", "What are good internships?").

2. **Implement Search Logic**
   - Install `sentence-transformers` (`pip install sentence-transformers`) for embeddings.
   - Develop a function to compute cosine similarity between query and questions.

3. **Create Search Endpoint**
   - Add a `/search/` endpoint in `views.py` to return top 3 matching questions.
   - Update `urls.py` to include the endpoint.

4. **Test and Innovate**
   - Test with queries like "BIM learning tips".
   - Innovate: Add query expansion (e.g., synonyms) using `nltk`.

**Deliverables**: Functional natural language search API

---

## Phase 4: Resume Parsing & Profile Scoring Integration
**Duration**: 1 day (Thursday, August 14, 2025)

### Tasks for AI Intern:
1. **Setup Resume Data**
   - Create sample resumes in `data/resumes.txt` (e.g., "Skills: Python, BIM; Experience: 2 years").

2. **Implement Parsing**
   - Install `spacy` (`pip install spacy`) and download a model (`python -m spacy download en_core_web_sm`).
   - Extract skills and experience with custom rules.

3. **Build Scoring Model**
   - Use `scikit-learn` to train a regression model on sample data (e.g., skill match, experience).
   - Innovate: Experiment with a small neural network using `tensorflow`.

4. **Create Scoring Endpoint**
   - Add a `/score/` endpoint in `views.py` to return a score.
   - Update `urls.py` accordingly.
   - Test with a sample resume.

**Deliverables**: Resume parsing and scoring API

---

## Phase 5: Integration, Testing, and Finalization
**Duration**: 1 day (Friday, August 15, 2025)

### Tasks for AI Intern:
1. **Integrate AI Components**
   - Link chatbot, recommendation engine, search, and scoring into a cohesive module.
   - Use Django views to route requests.

2. **Test End-to-End**
   - Test all endpoints with sample data.
   - Debug integration issues.

3. **Innovate and Polish**
   - Add personalized learning path suggestions using `k-means` clustering from `scikit-learn`.
   - Document code with comments and prepare a demo script.

4. **Finalize**
   - Share progress via the Collab Center.
   - Prepare for Phase 1 evaluation.

**Deliverables**: Fully integrated AI/ML module and demo-ready project

---

## Success Metrics per Phase
- **Phase 1**: Chatbot with AI intent recognition operational
- **Phase 2**: Recommendation engine with hybrid filtering working
- **Phase 3**: Natural language search API functional
- **Phase 4**: Resume parsing and scoring API complete
- **Phase 5**: Fully integrated AI/ML stack with demo

## Notes for AI Intern:
- Focus on data integrity and model accuracy
- Implement robust error handling and user feedback
- Optimize for performance in low-bandwidth African contexts
- Test AI components extensively with construction-tech data
- Ensure compatibility with multi-tenant backend
- Follow security best practices for user data