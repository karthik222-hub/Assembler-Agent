import os
from typing import Optional, List, Any
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class DynamicLLM:
    """Dynamic LLM that generates responses using intelligent prompt analysis"""
    
    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        return self._process_prompt(prompt)
    
    def _process_prompt(self, prompt: str) -> str:
        """Process any prompt and generate contextual response"""
        return self._simulate_intelligent_response(prompt)
    
    def _simulate_intelligent_response(self, prompt: str) -> str:
        """Generate dynamic responses based on user input analysis"""
        
        if "Generate exactly 4 variations" in prompt:
            user_input = self._extract_user_input(prompt)
            return self._generate_ideas_for_input(user_input)
        
        elif "suggest the best integration" in prompt:
            user_input = self._extract_user_input(prompt)
            return self._generate_integrations_for_input(user_input)
        
        elif "Design exactly 4 different output" in prompt:
            user_input = self._extract_user_input(prompt)
            return self._generate_outputs_for_input(user_input)
        
        elif "Respond naturally to:" in prompt:
            return self._generate_chat_response(prompt)
        
        return "I'm here to help with your request."
    
    def _extract_user_input(self, prompt: str) -> str:
        """Extract user input from prompt"""
        if '"' in prompt:
            start = prompt.find('"') + 1
            end = prompt.find('"', start)
            if start > 0 and end > start:
                return prompt[start:end]
        return "AI system"
    
    def _extract_key_concepts(self, user_input: str) -> dict:
        """Extract key concepts from user input"""
        words = user_input.lower().split()
        text = user_input.lower()
        
        # Common action words
        actions = ['help', 'assist', 'manage', 'track', 'analyze', 'create', 'generate', 'solve', 'learn', 'teach', 'organize', 'plan', 'monitor', 'optimize']
        # Common subjects with variations
        subjects = ['math', 'maths', 'mathematics', 'recipe', 'food', 'task', 'project', 'health', 'fitness', 'business', 'data', 'learning', 'education', 'finance', 'schedule', 'workout', 'diet']
        
        found_actions = [word for word in words if word in actions]
        found_subjects = [word for word in words if word in subjects]
        
        # Extract main subject with better detection
        main_subject = 'system'
        
        # Math-related detection
        if any(word in text for word in ['math', 'maths', 'mathematics', 'equation', 'calculation', 'algebra', 'geometry', 'calculus']):
            if any(word in text for word in ['problem', 'problems', 'homework', 'exercise']):
                main_subject = 'math problems'
            else:
                main_subject = 'mathematics'
        # Other specific detections
        elif any(word in text for word in ['recipe', 'cooking', 'food', 'meal']):
            main_subject = 'recipes'
        elif any(word in text for word in ['task', 'todo', 'productivity', 'schedule']):
            main_subject = 'tasks'
        elif any(word in text for word in ['health', 'fitness', 'workout', 'exercise']) and 'math' not in text:
            main_subject = 'fitness'
        elif any(word in text for word in ['business', 'sales', 'analytics', 'dashboard']):
            main_subject = 'business analytics'
        elif found_subjects:
            main_subject = found_subjects[0]
        
        return {
            'action': found_actions[0] if found_actions else 'help',
            'main_subject': main_subject,
            'all_actions': found_actions,
            'all_subjects': found_subjects
        }
    
    def _analyze_intent(self, user_input: str) -> str:
        """Analyze user intent from input"""
        words = user_input.lower()
        
        if any(word in words for word in ['learn', 'study', 'teach', 'tutor', 'education']):
            return 'learning'
        elif any(word in words for word in ['manage', 'organize', 'track', 'plan']):
            return 'management'
        elif any(word in words for word in ['analyze', 'report', 'insight', 'data']):
            return 'analysis'
        elif any(word in words for word in ['create', 'generate', 'build', 'make']):
            return 'creation'
        elif any(word in words for word in ['help', 'assist', 'support']):
            return 'assistance'
        else:
            return 'general'
    
    def _identify_domain(self, user_input: str) -> str:
        """Identify the domain/category of the user request"""
        text = user_input.lower()
        
        # Math-specific domain (prioritize over general education)
        if any(word in text for word in ['math', 'maths', 'mathematics', 'equation', 'calculation', 'algebra', 'geometry', 'calculus']):
            return 'math'
        # Education domain (non-math)
        elif any(word in text for word in ['learn', 'study', 'tutor', 'education', 'homework', 'lesson']):
            return 'education'
        # Health domain
        elif any(word in text for word in ['health', 'fitness', 'workout', 'diet', 'nutrition', 'exercise', 'medical']):
            return 'health'
        # Business domain
        elif any(word in text for word in ['business', 'sales', 'marketing', 'finance', 'revenue', 'customer', 'crm', 'analytics', 'dashboard']):
            return 'business'
        # Creative domain
        elif any(word in text for word in ['design', 'art', 'creative', 'content', 'writing', 'image', 'video']):
            return 'creative'
        # Productivity domain
        elif any(word in text for word in ['task', 'todo', 'productivity', 'schedule', 'calendar', 'reminder', 'organize']):
            return 'productivity'
        # Food domain
        elif any(word in text for word in ['recipe', 'food', 'cooking', 'meal', 'ingredient']):
            return 'food'
        else:
            return 'general'
    
    def _generate_ideas_for_input(self, user_input: str) -> str:
        """Generate 4 ideas dynamically based on user input analysis"""
        # Extract key concepts and intent from user input
        concepts = self._extract_key_concepts(user_input)
        intent = self._analyze_intent(user_input)
        domain = self._identify_domain(user_input)
        
        # Generate contextually relevant ideas
        ideas = []
        
        if domain == 'math':
            ideas = [
                "Interactive math tutor with step-by-step problem solving and detailed explanations",
                "AI-powered math homework assistant that guides students through complex equations",
                "Adaptive math learning platform with personalized difficulty adjustment",
                "Smart math problem generator with instant feedback and solution verification"
            ]
        elif domain == 'education':
            subject = concepts['main_subject']
            ideas = [
                f"Interactive {subject} tutor with personalized learning paths and real-time feedback",
                f"AI-powered {subject} assistant that adapts to individual learning styles and pace",
                f"Collaborative {subject} platform with peer learning and expert guidance",
                f"Gamified {subject} learning system with progress tracking and achievement rewards"
            ]
        elif domain == 'productivity':
            subject = concepts['main_subject']
            ideas = [
                f"Smart {subject} organizer with intelligent prioritization and scheduling",
                f"AI-driven {subject} assistant with predictive insights and automation",
                f"Collaborative {subject} workspace with team coordination and progress tracking",
                f"Mobile-first {subject} companion with offline capabilities and sync"
            ]
        elif domain == 'health':
            subject = concepts['main_subject']
            ideas = [
                f"Personalized {subject} tracker with health insights and recommendations",
                f"AI-powered {subject} coach with behavioral analysis and goal setting",
                f"Community-driven {subject} platform with peer support and expert advice",
                f"Comprehensive {subject} dashboard with data visualization and trends"
            ]
        elif domain == 'business':
            subject = concepts['main_subject']
            ideas = [
                f"Intelligent {subject} analyzer with market insights and trend prediction",
                f"Automated {subject} system with workflow optimization and reporting",
                f"Enterprise {subject} platform with scalable architecture and integration",
                f"Real-time {subject} dashboard with KPI tracking and alerts"
            ]
        elif domain == 'creative':
            subject = concepts['main_subject']
            ideas = [
                f"AI-assisted {subject} generator with style customization and inspiration",
                f"Collaborative {subject} studio with version control and feedback systems",
                f"Interactive {subject} platform with community sharing and discovery",
                f"Professional {subject} toolkit with advanced editing and export options"
            ]
        elif domain == 'food':
            ideas = [
                "Smart recipe recommendation system with dietary preferences and nutritional analysis",
                "AI-powered meal planning assistant with grocery list generation and budget tracking",
                "Interactive cooking companion with step-by-step voice guidance and timer management",
                "Social recipe sharing platform with personalized suggestions and community reviews"
            ]
        else:
            # Generic but contextual ideas based on extracted concepts
            action = concepts.get('action', 'help')
            subject = concepts.get('main_subject', 'system')
            
            # Create more specific ideas based on the actual user input
            if 'problem' in user_input.lower():
                ideas = [
                    f"AI-powered problem solver that analyzes and provides step-by-step solutions",
                    f"Interactive problem-solving assistant with guided tutorials and explanations",
                    f"Collaborative problem-solving platform with expert consultation and peer support",
                    f"Smart problem tracker with pattern recognition and solution recommendations"
                ]
            elif action == 'help' or action == 'assist':
                ideas = [
                    f"Intelligent assistant for {subject} with personalized guidance and support",
                    f"AI-powered helper that learns your preferences and adapts to your needs",
                    f"Interactive support system with real-time assistance and expert knowledge",
                    f"Smart companion for {subject} with proactive suggestions and automation"
                ]
            else:
                ideas = [
                    f"Intelligent system to {action} {subject} with AI-powered insights and automation",
                    f"Collaborative platform for {subject} with real-time updates and team coordination",
                    f"Mobile-optimized solution for {subject} with offline capabilities and cloud sync",
                    f"Advanced analytics dashboard for {subject} with predictive modeling and reporting"
                ]
        
        return "\n".join([f"{i+1}. {idea}" for i, idea in enumerate(ideas)])
    
    def _generate_integrations_for_input(self, user_input: str) -> str:
        """Generate relevant integrations based on user input analysis"""
        domain = self._identify_domain(user_input)
        concepts = self._extract_key_concepts(user_input)
        
        integrations = []
        
        if domain == 'math':
            integrations = [
                ("API", "Wolfram Alpha API", "Advanced mathematical computations and step-by-step solutions"),
                ("API", "Khan Academy API", "Math educational content and practice problems"),
                ("Database", "PostgreSQL", "Student progress tracking and math problem history"),
                ("API", "Symbolab API", "Mathematical equation solving and graphing capabilities")
            ]
        elif domain == 'education':
            integrations = [
                ("API", "OpenAI API", "AI-powered tutoring and content generation"),
                ("Database", "PostgreSQL", "Student progress and learning analytics"),
                ("API", "Google Classroom API", "Educational platform integration"),
                ("SaaS", "Zoom API", "Video conferencing for virtual tutoring")
            ]
        elif domain == 'health':
            integrations = [
                ("API", "Apple HealthKit API", "Health data integration and tracking"),
                ("Database", "PostgreSQL", "Secure health data storage and analytics"),
                ("API", "Fitbit API", "Fitness tracking and activity monitoring"),
                ("SaaS", "Twilio API", "Health reminders and notifications")
            ]
        elif domain == 'business':
            integrations = [
                ("API", "Salesforce API", "CRM integration and customer data management"),
                ("Database", "PostgreSQL", "Business data storage and analytics"),
                ("API", "Stripe API", "Payment processing and financial transactions"),
                ("Cloud", "AWS Services", "Scalable cloud infrastructure and deployment")
            ]
        elif domain == 'creative':
            integrations = [
                ("API", "Adobe Creative SDK", "Creative tools and asset management"),
                ("Database", "MongoDB", "Creative project and asset storage"),
                ("API", "Unsplash API", "Stock photography and visual assets"),
                ("Cloud", "AWS S3", "Media file storage and content delivery")
            ]
        elif domain == 'productivity':
            integrations = [
                ("API", "Google Calendar API", "Schedule management and event creation"),
                ("Database", "PostgreSQL", "Task and project data management"),
                ("SaaS", "Slack API", "Team communication and notifications"),
                ("API", "Trello API", "Project management and workflow tracking")
            ]
        elif domain == 'food':
            integrations = [
                ("API", "Spoonacular API", "Recipe data and nutritional information"),
                ("Database", "MongoDB", "User preferences and recipe history"),
                ("API", "Edamam API", "Food database and nutrition analysis"),
                ("API", "Instacart API", "Grocery delivery and shopping integration")
            ]
        else:
            # Generic integrations based on common needs
            integrations = [
                ("Database", "PostgreSQL", "Reliable data storage and management"),
                ("API", "OpenAI API", "AI capabilities and natural language processing"),
                ("Cloud", "AWS Services", "Scalable cloud infrastructure"),
                ("API", "SendGrid API", "Email notifications and communication")
            ]
        
        return "\n\n".join([f"Type: {type_}\nName: {name}\nPurpose: {purpose}" for type_, name, purpose in integrations[:4]])
    
    def _generate_outputs_for_input(self, user_input: str) -> str:
        """Generate 4 output formats based on user input analysis"""
        domain = self._identify_domain(user_input)
        concepts = self._extract_key_concepts(user_input)
        intent = self._analyze_intent(user_input)
        
        outputs = []
        
        if domain == 'math':
            outputs = [
                ("Step-by-Step Solutions", "Detailed mathematical solutions with explanations for each step"),
                ("Interactive Math Visualizations", "Dynamic graphs, equations, and geometric representations"),
                ("Practice Problem Generator", "Customized math problems with varying difficulty and instant feedback"),
                ("Math Progress Dashboard", "Learning analytics showing math skills, strengths, and improvement areas")
            ]
        elif domain == 'education':
            outputs = [
                ("Interactive Lessons", "Multimedia educational content with quizzes and assessments"),
                ("Progress Reports", "Detailed learning analytics with personalized recommendations"),
                ("Study Materials", "Generated notes, flashcards, and practice exercises"),
                ("Achievement System", "Gamified learning rewards and milestone tracking")
            ]
        elif domain == 'health':
            outputs = [
                ("Health Dashboard", "Real-time health metrics with trends and insights"),
                ("Personalized Reports", "Custom health reports with recommendations and goals"),
                ("Mobile Notifications", "Smart health reminders and motivational messages"),
                ("Data Export", "Health data in standard formats for sharing with healthcare providers")
            ]
        elif domain == 'business':
            outputs = [
                ("Executive Dashboard", "High-level business metrics with KPI tracking and alerts"),
                ("Detailed Reports", "Comprehensive business analysis with insights and recommendations"),
                ("API Integration", "RESTful endpoints for seamless system integration"),
                ("Mobile Alerts", "Critical business notifications and real-time updates")
            ]
        elif domain == 'creative':
            outputs = [
                ("Creative Assets", "Generated content in various formats and styles"),
                ("Project Gallery", "Visual portfolio with sharing and collaboration features"),
                ("Export Options", "Multiple file formats for different platforms and uses"),
                ("Inspiration Feed", "Curated content and trending ideas for creative projects")
            ]
        elif domain == 'productivity':
            outputs = [
                ("Task Dashboard", "Visual task management with progress tracking and priorities"),
                ("Calendar Integration", "Time-based scheduling with deadlines and reminders"),
                ("Progress Analytics", "Productivity insights with completion rates and trends"),
                ("Mobile Sync", "Cross-device synchronization with offline capabilities")
            ]
        elif domain == 'food':
            outputs = [
                ("Recipe Cards", "Structured recipes with ingredients, steps, and nutritional info"),
                ("Shopping Lists", "Organized grocery lists with quantities and store sections"),
                ("Meal Plans", "Weekly meal schedules with prep time and difficulty ratings"),
                ("Cooking Videos", "Step-by-step cooking instructions with visual guidance")
            ]
        else:
            # Generic but contextual outputs based on user intent
            subject = concepts.get('main_subject', 'data')
            
            if 'problem' in user_input.lower():
                outputs = [
                    ("Solution Steps", "Clear, step-by-step problem-solving guidance with explanations"),
                    ("Interactive Help", "Real-time assistance with hints, tips, and solution verification"),
                    ("Progress Tracking", "Problem-solving history with difficulty progression and achievements"),
                    ("Expert Consultation", "Access to expert help and community support when needed")
                ]
            elif intent == 'assistance':
                outputs = [
                    ("Personalized Assistance", f"Tailored help and guidance for {subject} based on your needs"),
                    ("Interactive Support", f"Real-time {subject} assistance with smart suggestions"),
                    ("Learning Resources", f"Educational materials and tutorials for {subject} mastery"),
                    ("Progress Insights", f"Analytics showing your {subject} improvement and achievements")
                ]
            else:
                outputs = [
                    ("Interactive Interface", f"User-friendly dashboard for {subject} management and visualization"),
                    ("Detailed Reports", f"Comprehensive {subject} analysis with insights and recommendations"),
                    ("Mobile Access", f"Mobile-optimized {subject} access with offline capabilities"),
                    ("API Integration", f"Programmatic {subject} access for system integration")
                ]
        
        return "\n".join([f"{i+1}. Format: {format_} - Description: {desc}" for i, (format_, desc) in enumerate(outputs)])
    
    def _generate_chat_response(self, prompt: str) -> str:
        """Generate dynamic chat responses based on agent context"""
        parts = prompt.split("Respond naturally to:")
        if len(parts) < 2:
            return "I'm here to help! What would you like to know?"
        
        context = parts[0].strip()
        user_message = parts[1].strip()
        
        # Extract agent information from context
        agent_name = "Assistant"
        agent_purpose = "help you"
        
        if "You are" in context:
            try:
                agent_info = context.split("You are")[1].split(".")[0].strip()
                if "," in agent_info:
                    agent_name = agent_info.split(",")[0].strip()
                    agent_purpose = agent_info.split(",")[1].strip()
            except:
                pass
        
        # Generate contextual response based on agent purpose and user message
        message_lower = user_message.lower()
        
        if 'math' in agent_purpose.lower() or 'mathematics' in agent_purpose.lower():
            return f"Hello! I'm {agent_name}, your {agent_purpose}. I can help you solve math problems, explain concepts step-by-step, and provide practice exercises. What math topic would you like to work on?"
        elif 'recipe' in agent_purpose.lower() or 'food' in agent_purpose.lower():
            return f"Hi! I'm {agent_name}, your {agent_purpose}. I can help you discover recipes, plan meals, and provide cooking guidance. What would you like to cook today?"
        elif 'task' in agent_purpose.lower() or 'productivity' in agent_purpose.lower():
            return f"Hello! I'm {agent_name}, your {agent_purpose}. I can help you stay organized, manage deadlines, and boost your productivity. How can I assist you today?"
        else:
            return f"Hello! I'm {agent_name}, created to {agent_purpose}. I'm here to provide helpful assistance tailored to your needs. How can I help you with '{user_message}'?"

class GroqLLM:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if api_key:
            try:
                from groq import Groq
                self.client = Groq(api_key=api_key)
                self.model = "llama-3.1-8b-instant"
                self.use_real_llm = True
            except Exception:
                self.use_real_llm = False
        else:
            self.use_real_llm = False
        
        # Always initialize dynamic client as fallback
        self.dynamic_client = DynamicLLM()
        if not self.use_real_llm:
            print("INFO: Using dynamic prompt-based responses (set GROQ_API_KEY for real LLM)")
    
    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        if not self.use_real_llm:
            return self.dynamic_client._call(prompt, stop)
        
        try:
            # Use real LLM with the full prompt for dynamic generation
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                max_tokens=1024,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"LLM API error: {e}. Falling back to dynamic responses.")
            return self.dynamic_client._call(prompt, stop)
    
    @property
    def _llm_type(self) -> str:
        return "groq" if self.use_real_llm else "dynamic"

llm_client = GroqLLM()