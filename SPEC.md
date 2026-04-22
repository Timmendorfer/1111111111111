# Grammar Tutor Bot - Specification

## Project Overview
- **Project name**: Grammar Tutor Bot
- **Type**: Single-page web application (HTML/CSS/JS)
- **Core functionality**: AI-powered English grammar tutor with interactive exercises
- **Target users**: English language learners

## UI/UX Specification

### Layout Structure
- **Header**: Title and API key input (collapsible)
- **Main area**: Two-column layout
  - Left: Exercise area (60%)
  - Right: Chat panel (40%)
- **Responsive**: Stack vertically on mobile (<768px)

### Visual Design
- **Color palette**:
  - Background: #0f172a (dark slate)
  - Card background: #1e293b
  - Primary accent: #3b82f6 (blue)
  - Success: #22c55e (green)
  - Error: #ef4444 (red)
  - Warning: #f59e0b (amber)
  - Text primary: #f8fafc
  - Text secondary: #94a3b8
  - Border: #334155

- **Typography**:
  - Font family: "Inter", -apple-system, sans-serif
  - Headings: 1.5rem - 2rem
  - Body: 1rem
  - Code/answers: 1.1rem

- **Spacing**: 8px base unit (8, 16, 24, 32)

- **Visual effects**:
  - Card shadows: 0 4px 24px rgba(0,0,0,0.4)
  - Smooth transitions: 0.3s ease
  - Subtle glow on focus: 0 0 0 3px rgba(59, 130, 246, 0.3)
  - Border glow on hover: 0 0 20px rgba(59, 130, 246, 0.2)

### Components

#### 1. API Key Panel
- Collapsible panel in header
- Input field for API key (password type with show/hide toggle)
- Save button
- Status indicator (connected/disconnected)

#### 2. Topic Selection
- Grid of topic cards (2-3 columns)
- Topics: Present Simple, Present Continuous, Past Simple, Past Continuous, Future Tenses, Conditionals, Passive Voice, Modal Verbs
- Each card: emoji icon + title + description
- Hover: lift effect with glow

#### 3. Exercise Panel
- Topic title display with back button
- Instruction text
- Exercise text (question)
- Input field for answer
- Submit button
- Feedback area (success/error message with explanation)

#### 4. Answers Panel (Collapsible)
- Toggle button "Show/Hide Answers"
- Contains correct answers list
- Hidden by default with blur effect on content
- Click to reveal

#### 5. Chat Panel
- Fixed header "Ask AI"
- Message list (scrollable)
- User messages: right-aligned, blue background
- AI messages: left-aligned, dark background
- Input field + send button
- Typing indicator

## Functionality Specification

### User Flow
1. User enters API key → Connect
2. User selects topic → AI generates exercise
3. User types answer → Submit
4. AI checks answer:
   - **Correct** → Show success feedback + explanation → Return to topic selection after 2.5s
   - **Incorrect** → Show error feedback + hint → Stay on exercise (step 3)
5. User can use chat anytime to ask questions about grammar or current exercise

### Core Features

1. **API Connection**
   - Input field for API key (supports OpenRouter format)
   - Connect button with status indicator
   - Default API key stored in code (optional)

2. **Topic Selection**
   - Grid of 8 grammar topics
   - Click to trigger exercise generation
   - Smooth transition to exercise view

3. **Exercise Generation**
   - Send request to AI with topic
   - Generate JSON: instruction, question, hint, correctAnswers, explanation
   - Display loading state while generating
   - Handle errors gracefully

4. **Answer Submission**
   - Text input field
   - Submit on button click or Enter key
   - Normalize input (trim, lowercase for comparison)

5. **Answer Checking**
   - Compare user answer with correct answers (case-insensitive)
   - Allow whitespace variations
   - **Correct**: Show success message + explanation, auto-return to topics after 2.5s
   - **Incorrect**: Show error message + hint, stay on exercise, clear input for retry

6. **Answers Panel**
   - Toggle visibility on click
   - Show correct answers for current exercise
   - Blur content when hidden (click to reveal)

7. **AI Chat**
   - Send messages to AI API
   - Include context (current topic, exercise) in requests
   - Display responses in chat format
   - Typing indicator while waiting

### API Integration
- Compatible with OpenRouter API
- Default model: openai/gpt-4o-mini
- System prompt for grammar tutoring
- Temperature: 0.7

## Acceptance Criteria

- [x] API key can be entered and saved
- [x] Topic grid displays all 8 topics
- [x] Clicking topic generates new exercise via AI
- [x] Answer input accepts text and submits on Enter
- [x] Correct answer shows success feedback + returns to topics after 2.5s
- [x] Wrong answer shows error feedback + allows retry (stays on exercise)
- [x] Answers panel toggles visibility with blur effect
- [x] Chat sends messages and displays AI responses
- [x] Responsive layout works on mobile
- [x] Loading states shown during API calls
- [x] Error handling for API failures