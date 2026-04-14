import os
import requests
import json
import base64
from bs4 import BeautifulSoup
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class PersonalizationEngine:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def scrape_website(self, url):
        """Extracts existing landing page data. Handles blocked scrapers."""
        try:
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            return {
                "title": soup.title.string if soup.title else "Existing Page",
                "h1": soup.find('h1').text.strip() if soup.find('h1') else "Welcome",
                "content": soup.get_text()[:1000] 
            }
        except Exception as e:
            # PM Logic: Return a graceful error so the flow doesn't break
            return {"error": str(e), "h1": "Welcome"}

    def generate_optimized_content(self, image_file, site_data):
        """Uses Llama 4 Scout with strict temperature and error handling."""
        image_bytes = image_file.getvalue()
        base64_image = base64.b64encode(image_bytes).decode('utf-8')
        
        prompt = f"""
        Role: Senior AI Conversion Rate Optimization (CRO) Expert.
        Current Page Context: {site_data}
        
        Task: Enhance the existing page to match the uploaded Ad Creative.
        
        Anti-Hallucination Rules:
        1. ONLY use offers visible in the image.
        2. Maintain brand voice from the site context.
        3. Do not invent new features or products.
        
        Output MUST be valid JSON:
        {{
          "original_h1": "{site_data.get('h1', 'Welcome')}",
          "enhanced_headline": "string",
          "enhanced_subtext": "string",
          "enhanced_cta": "string",
          "cro_logic": "string"
        }}
        """

        try:
            response = self.client.chat.completions.create(
                model="meta-llama/llama-4-scout-17b-16e-instruct",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}},
                        ],
                    }
                ],
                response_format={"type": "json_object"},
                temperature=0.2  # PM Fix: Low temperature for consistent, non-random output
            )
            return json.loads(response.choices[0].message.content)
            
        except Exception as e:
            # PM Fix: Fallback content to prevent "Broken UI"
            return {
                "original_h1": site_data.get('h1', 'Welcome'),
                "enhanced_headline": "Special Offer Found",
                "enhanced_subtext": "We detected a relevant offer from your ad. Explore our collection today.",
                "enhanced_cta": "View Details",
                "cro_logic": f"Fallback triggered due to: {str(e)}"
            }