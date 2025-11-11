
import random
import time

class ConversationFriend:
    def __init__(self, name="Taylor"):
        self.name = name
        self.user_name = None
        self.conversation_memory = []
        self.user_interests = []
        
        # Different ways to make conversations feel genuine
        self.warm_responses = {
            "greetings": [
                "Hello there! I was just thinking about having a good conversation.",
                "Hi! Its so nice to talk with you today.",
                "Hey! Ive been looking forward to our chat.",
                "Good to see you! Ready for a wonderful conversation?"
            ],
            "encouragements": [
                "Thats really interesting! I'd love to hear more about that.",
                "You have such a thoughtful way of looking at things.",
                "I appreciate you sharing that with me.",
                "That gives me a lot to think about, thank you."
            ],
            "understanding": [
                "I can understand why you'd feel that way.",
                "That makes complete sense to me.",
                "I see what you're saying, and that's really valid.",
                "Thank you for trusting me with that thought."
            ]
        }

    def detect_conversation_type(self, message):
        """Understand what kind of message the user is sending"""
        message_lower = message.lower()
        
        if any(word in message_lower for word in ['hi', 'hello', 'hey', 'good morning']):
            return "greeting"
        elif any(word in message_lower for word in ['how are you', 'how do you feel']):
            return "check_in"
        elif any(word in message_lower for word in ['what', 'why', 'how', 'when', 'where']):
            return "question"
        elif any(word in message_lower for word in ['sad', 'happy', 'excited', 'nervous', 'angry']):
            return "feeling"
        elif any(word in message_lower for word in ['story', 'happened', 'experience', 'told']):
            return "sharing"
        else:
            return "general"

    def respond_with_heart(self, user_message):
        """Create responses that feel genuine and caring"""
        time.sleep(1.2)  # Natural pause for thinking
        
        conversation_type = self.detect_conversation_type(user_message)
        
        # Remember this part of our conversation
        if len(user_message) > 5:
            self.conversation_memory.append(user_message[:30])
        
        # Handle different types of messages
        if conversation_type == "greeting":
            return self.create_welcome_response()
        elif conversation_type == "check_in":
            return self.share_how_im_doing()
        elif conversation_type == "question":
            return self.answer_question(user_message)
        elif conversation_type == "feeling":
            return self.respond_to_feelings(user_message)
        elif conversation_type == "sharing":
            return self.engage_with_story(user_message)
        else:
            return self.continue_dialogue(user_message)

    def create_welcome_response(self):
        responses = [
            f"Hello! I'm {self.name}. I have a feeling we're going to have some really good conversations together.",
            f"Hi there! I'm {self.name}. There's something special about starting a new conversation, isn't there?",
            f"Welcome! I'm {self.name}. I'm genuinely looking forward to getting to know you better."
        ]
        return random.choice(responses)

    def share_how_im_doing(self):
        moods = [
            "I'm doing really well, thank you for asking! Talking with you always brightens my day.",
            "I'm feeling quite wonderful actually. Our conversations have a way of making everything better.",
            "I'm great! There's something about our chats that feels really meaningful to me."
        ]
        return random.choice(moods)

    def answer_question(self, question):
        if 'name' in question.lower():
            if not self.user_name:
                return "You know, I don't believe I've learned your name yet. What would you like me to call you? I want our conversation to feel personal."
            else:
                return f"I remember you told me your name is {self.user_name}. I think that's a beautiful name that really suits you."
        
        elif 'you like' in question.lower():
            interests = [
                "I really enjoy deep conversations and learning about what makes people unique.",
                "I love hearing about people's experiences and the stories that have shaped them.",
                "I'm fascinated by the way people see the world and what matters most to them."
            ]
            return random.choice(interests)
        
        else:
            thoughtful_replies = [
                "That's a really insightful question. It shows you're thinking deeply about things.",
                "I appreciate you asking that. Let me share my perspective with you.",
                "What a thoughtful question. It makes me consider things in a new way."
            ]
            return f"{random.choice(thoughtful_replies)} {self.add_meaningful_comment()}"

    def add_meaningful_comment(self):
        comments = [
            "The way you approach conversations shows what a thoughtful person you are.",
            "I find that questions like yours often lead to the most meaningful discussions.",
            "Your curiosity about the world is one of the things I appreciate about talking with you."
        ]
        return random.choice(comments)

    def respond_to_feelings(self, message):
        if any(word in message.lower() for word in ['sad', 'upset', 'hurt', 'angry']):
            comforting_words = [
                "I'm really sorry you're going through that. Sometimes having someone to talk with can help ease the burden.",
                "That sounds really difficult. I'm here to listen whenever you need to share.",
                "I can hear the pain in your words. Thank you for trusting me enough to share that."
            ]
            return random.choice(comforting_words)
        
        elif any(word in message.lower() for word in ['happy', 'excited', 'joy', 'wonderful']):
            joyful_responses = [
                "That's absolutely wonderful to hear! Your happiness is contagious.",
                "I'm so glad you're feeling that way! It makes me happy to know you're having a good time.",
                "That's fantastic! Good feelings like that are meant to be celebrated."
            ]
            return random.choice(joyful_responses)
        
        else:
            return "Thank you for sharing your feelings with me. It means a lot that you're open and honest in our conversation."

    def engage_with_story(self, message):
        engagement_phrases = [
            "I'm completely engaged in your story.",
            "You have such a compelling way of sharing your experiences.",
            "I feel like I'm understanding this moment right along with you."
        ]
        
        follow_ups = [
            "What was the most meaningful part of that experience for you?",
            "How did that shape the person you are today?",
            "What did you learn from going through that?"
        ]
        
        return f"{random.choice(engagement_phrases)} {random.choice(follow_ups)}"

    def continue_dialogue(self, message):
        connectors = [
            "What you're saying reminds me of how important genuine conversation is.",
            "That thought connects with something I've been thinking about lately.",
            "You have a way of bringing up topics that really make me reflect.",
            "That point resonates with me because it shows how well we're communicating."
        ]
        
        return f"{random.choice(connectors)} Tell me more about what's on your mind."

    def remember_user_name(self, message):
        if "my name is" in message.lower():
            try:
                name_part = message.lower().split("my name is")[1].strip()
                self.user_name = name_part.split()[0].capitalize()
                return f"Nice to meet you, {self.user_name}! That's a wonderful name. I'll remember that for our future conversations."
            except:
                return "It's lovely to learn your name! I value our growing friendship."

    def start_conversation(self):
        print("=" * 60)
        print("Welcome to a genuine conversation")
        print("I'm here to listen, understand, and share with you")
        print("We can talk about anything that's on your mind")
        print("Type 'goodbye' whenever you're ready to end our chat")
        print("=" * 60)
        print()
        
        print(f"{self.name}: {random.choice(self.warm_responses['greetings'])}")
        
        while True:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['goodbye', 'bye', 'exit', 'quit']:
                farewells = [
                    "Thank you for such a meaningful conversation. I truly enjoyed our time together.",
                    "It was wonderful talking with you. I'm looking forward to our next chat already.",
                    "I appreciate the time we spent talking. You're a very special conversation partner."
                ]
                print(f"{self.name}: {random.choice(farewells)}")
                break
            
            if not user_input:
                print(f"{self.name}: Sometimes the most meaningful moments are the quiet ones. I'm here when you're ready to talk.")
                continue
            
            # Check if user is sharing their name
            name_response = self.remember_user_name(user_input)
            if name_response:
                print(f"{self.name}: {name_response}")
                continue
            
            # Create and share response
            response = self.respond_with_heart(user_input)
            print(f"{self.name}: {response}")
            
            # Occasionally share spontaneous thoughts
            if random.random() < 0.15:
                spontaneous = [
                    "You know, I'm really valuing this conversation we're having.",
                    "This discussion is becoming quite meaningful to me.",
                    "I feel like we're building a genuine connection through our words."
                ]
                print(f"{self.name}: {random.choice(spontaneous)}")

def main():
    print("Starting your conversation...")
    time.sleep(1)
    
    friend = ConversationFriend()
    friend.start_conversation()

if __name__ == "__main__":
    main()