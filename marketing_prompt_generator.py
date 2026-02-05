"""
🎯 AI MARKETING PROMPT GENERATOR
A practical tool for creating marketing prompts and strategies
Perfect for beginners in IT marketing
"""

import datetime

class MarketingPromptGenerator:
    """Generate customized marketing prompts for IT professionals"""
    
    def __init__(self):
        self.current_date = datetime.datetime.now()
        
    def generate_social_media_prompt(self):
        """Generate a social media marketing prompt"""
        print("\n" + "="*70)
        print("📱 SOCIAL MEDIA PROMPT GENERATOR")
        print("="*70)
        
        platforms = ["LinkedIn", "Twitter", "Instagram", "Facebook"]
        topics = ["AI/ML", "Cloud Computing", "Cybersecurity", "DevOps", "Web3"]
        
        print("\nAvailable Platforms:", ", ".join(platforms))
        print("Popular Topics:", ", ".join(topics))
        
        platform = input("\nEnter platform (or press Enter for LinkedIn): ").strip() or "LinkedIn"
        topic = input("Enter topic (or press Enter for AI/ML): ").strip() or "AI/ML"
        audience = input("Target audience (e.g., startups, enterprises): ").strip() or "tech professionals"
        
        prompt = f"""
🎯 PROMPT FOR AI TOOL (Copy & Paste):
─────────────────────────────────────────────────────────────
Create a compelling {platform} post about {topic} for {audience}.
Requirements:
- Engaging and professional tone
- Include 1-2 relevant hashtags
- Keep it concise and actionable
- Include a call-to-action
- Current date context: {self.current_date.strftime('%B %d, %Y')}
─────────────────────────────────────────────────────────────
        """
        print(prompt)
    
    def generate_email_prompt(self):
        """Generate an email marketing prompt"""
        print("\n" + "="*70)
        print("📧 EMAIL MARKETING PROMPT GENERATOR")
        print("="*70)
        
        email_types = ["Welcome", "Promotional", "Newsletter", "Follow-up", "Webinar Invitation"]
        
        print("\nEmail Types Available:")
        for i, email_type in enumerate(email_types, 1):
            print(f"  {i}. {email_type}")
        
        try:
            choice = int(input("\nSelect email type (1-5): "))
            email_type = email_types[choice - 1] if 1 <= choice <= 5 else "Newsletter"
        except:
            email_type = "Newsletter"
        
        product = input("Product/Service name: ").strip() or "Software Solution"
        company = input("Company name: ").strip() or "Your Company"
        
        prompt = f"""
🎯 PROMPT FOR AI TOOL (Copy & Paste):
─────────────────────────────────────────────────────────────
Write a professional {email_type} email for {company}.
Product: {product}
Requirements:
- Subject line should be compelling and click-worthy
- Body: 150-200 words
- Professional but friendly tone
- Include clear call-to-action (CTA)
- Mobile-friendly formatting
- Avoid spam trigger words
─────────────────────────────────────────────────────────────
        """
        print(prompt)
    
    def generate_content_strategy(self):
        """Generate a content marketing strategy prompt"""
        print("\n" + "="*70)
        print("📊 CONTENT STRATEGY PROMPT GENERATOR")
        print("="*70)
        
        industry = input("Your industry (e.g., fintech, healthcare IT): ").strip() or "IT Services"
        target = input("Target audience: ").strip() or "Business Managers"
        goal = input("Marketing goal (e.g., lead generation, brand awareness): ").strip() or "Lead Generation"
        
        prompt = f"""
🎯 PROMPT FOR AI TOOL (Copy & Paste):
─────────────────────────────────────────────────────────────
Create a 3-month content marketing strategy for {industry}.
Target Audience: {target}
Goal: {goal}

Provide:
1. Weekly blog topics (12 ideas)
2. Social media content calendar (4 weeks)
3. Email campaign outline (3 campaigns)
4. Video/Webinar topics (3 ideas)
5. SEO keyword targets (15 keywords)
6. Metrics to track success

Format as an actionable plan with dates and deliverables.
─────────────────────────────────────────────────────────────
        """
        print(prompt)
    
    def generate_seo_prompt(self):
        """Generate an SEO optimization prompt"""
        print("\n" + "="*70)
        print("🔍 SEO OPTIMIZATION PROMPT GENERATOR")
        print("="*70)
        
        product = input("Product/Service to optimize: ").strip() or "Cloud Platform"
        location = input("Geographic location (optional): ").strip()
        
        prompt = f"""
🎯 PROMPT FOR AI TOOL (Copy & Paste):
─────────────────────────────────────────────────────────────
Generate SEO keywords and content strategy for: {product}
{f'Location: {location}' if location else ''}

Provide:
1. 20 long-tail keywords with search volume
2. 10 short-tail keywords
3. 5 SEO-optimized article titles
4. Meta descriptions for each title
5. Internal linking suggestions
6. Backlink strategy ideas
7. Content clusters for topical authority

Format: Organized table with keyword difficulty scores.
─────────────────────────────────────────────────────────────
        """
        print(prompt)
    
    def generate_product_launch(self):
        """Generate a product launch marketing prompt"""
        print("\n" + "="*70)
        print("🚀 PRODUCT LAUNCH PROMPT GENERATOR")
        print("="*70)
        
        product_name = input("Product name: ").strip() or "New Software Platform"
        product_desc = input("What does it do? (brief description): ").strip() or "Solves business problems"
        target = input("Target customers: ").strip() or "SMBs"
        
        prompt = f"""
🎯 PROMPT FOR AI TOOL (Copy & Paste):
─────────────────────────────────────────────────────────────
Create a comprehensive product launch marketing plan for:
Product: {product_name}
Description: {product_desc}
Target Market: {target}

Include:
1. 1-week pre-launch campaign
2. Launch day marketing activities
3. 4-week post-launch strategy
4. Press release outline
5. Social media announcement templates (3 versions)
6. Email announcement campaign
7. Influencer outreach list
8. Success metrics and KPIs

Provide specific copy, headlines, and calls-to-action.
─────────────────────────────────────────────────────────────
        """
        print(prompt)
    
    def display_menu(self):
        """Display main menu"""
        while True:
            print("\n" + "="*70)
            print("🎯 AI MARKETING PROMPT GENERATOR - MAIN MENU")
            print("="*70)
            print("\n1. Generate Social Media Prompt")
            print("2. Generate Email Marketing Prompt")
            print("3. Generate Content Strategy Prompt")
            print("4. Generate SEO Optimization Prompt")
            print("5. Generate Product Launch Prompt")
            print("6. View Quick Tips")
            print("7. Exit")
            
            choice = input("\n📌 Select option (1-7): ").strip()
            
            if choice == "1":
                self.generate_social_media_prompt()
            elif choice == "2":
                self.generate_email_prompt()
            elif choice == "3":
                self.generate_content_strategy()
            elif choice == "4":
                self.generate_seo_prompt()
            elif choice == "5":
                self.generate_product_launch()
            elif choice == "6":
                self.show_tips()
            elif choice == "7":
                print("\n✅ Thank you for using Marketing Prompt Generator!")
                print("💡 Remember: Good prompts = Better AI output!\n")
                break
            else:
                print("❌ Invalid choice. Please try again.")
    
    def show_tips(self):
        """Show tips for effective prompts"""
        print("\n" + "="*70)
        print("💡 TIPS FOR BETTER MARKETING PROMPTS")
        print("="*70)
        print("""
1️⃣  BE SPECIFIC
   ❌ "Write marketing content"
   ✅ "Write a LinkedIn post (120 words) about AI for small businesses"

2️⃣  PROVIDE CONTEXT
   Include: Target audience, tone, format, length, goals

3️⃣  SET CLEAR REQUIREMENTS
   Add: Do's and Don'ts, style guide, key messages to include

4️⃣  GIVE EXAMPLES
   Show 1-2 examples of what you want (if possible)

5️⃣  USE ACTION WORDS
   Start with: "Create", "Write", "Generate", "Develop", "Design"

6️⃣  INCLUDE METRICS
   Tell AI what success looks like (engagement, conversions, etc.)

7️⃣  ITERATE & REFINE
   First output good? Ask AI to "improve by making it more [X]"

8️⃣  MENTION AUDIENCE
   Always specify WHO you're writing for (age, role, industry)

📝 EXAMPLE OF GREAT PROMPT:
"Write an SEO-optimized blog post (800 words) for IT managers
about cost savings from cloud migration. Include:
- 3 real statistics
- 2 case study examples  
- Internal link opportunities
- CTA button text
- Professional but accessible tone"
        """)

def main():
    """Run the application"""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║        🎯 AI MARKETING PROMPT GENERATOR FOR BEGINNERS 🎯         ║
║                                                                  ║
║  Create professional marketing prompts to use with ChatGPT,      ║
║  Claude, Gemini, or any other AI tool!                          ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
    """)
    
    generator = MarketingPromptGenerator()
    generator.display_menu()

if __name__ == "__main__":
    main()
