"""
Web scraping tools for finding learning resources.
"""
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Any
import time
from urllib.parse import urljoin, urlparse
from config.settings import settings

class WebScraper:
    """Web scraper for finding learning resources."""
    
    def __init__(self):
        """Initialize the web scraper."""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def search_learning_resources(self, skill: str, topic: str = None) -> List[Dict[str, Any]]:
        """
        Search for learning resources related to a skill.
        
        Args:
            skill: The skill to search for
            topic: Optional specific topic
            
        Returns:
            List of learning resources
        """
        resources = []
        search_query = f"{skill} {topic}" if topic else skill
        
        # Search on multiple platforms
        for platform in settings.LEARNING_PLATFORMS:
            try:
                platform_resources = self._search_platform(platform, search_query)
                resources.extend(platform_resources)
                time.sleep(1)  # Be respectful to servers
            except Exception as e:
                print(f"Error searching {platform}: {e}")
        
        return resources[:settings.MAX_RESULTS_PER_SEARCH]
    
    def _search_platform(self, platform: str, query: str) -> List[Dict[str, Any]]:
        """Search for resources on a specific platform."""
        resources = []
        
        if "coursera.org" in platform:
            resources.extend(self._search_coursera(query))
        elif "edx.org" in platform:
            resources.extend(self._search_edx(query))
        elif "khanacademy.org" in platform:
            resources.extend(self._search_khan_academy(query))
        elif "freecodecamp.org" in platform:
            resources.extend(self._search_freecodecamp(query))
        elif "w3schools.com" in platform:
            resources.extend(self._search_w3schools(query))
        
        return resources
    
    def _search_coursera(self, query: str) -> List[Dict[str, Any]]:
        """Search Coursera for courses."""
        try:
            # Coursera search API endpoint
            url = f"https://www.coursera.org/search?query={query}"
            response = self.session.get(url, timeout=settings.REQUEST_TIMEOUT)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                courses = soup.find_all('div', class_='cds-ProductCard')
                
                resources = []
                for course in courses[:3]:  # Limit to 3 results
                    title_elem = course.find('h3')
                    if title_elem:
                        title = title_elem.get_text(strip=True)
                        link = course.find('a')
                        url = urljoin("https://www.coursera.org", link['href']) if link else ""
                        
                        resources.append({
                            "title": title,
                            "url": url,
                            "platform": "Coursera",
                            "type": "course",
                            "free": "Free" in title or "free" in title.lower()
                        })
                
                return resources
        except Exception as e:
            print(f"Error searching Coursera: {e}")
        
        return []
    
    def _search_edx(self, query: str) -> List[Dict[str, Any]]:
        """Search edX for courses."""
        try:
            url = f"https://www.edx.org/search?q={query}"
            response = self.session.get(url, timeout=settings.REQUEST_TIMEOUT)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                courses = soup.find_all('div', class_='discovery-card')
                
                resources = []
                for course in courses[:3]:
                    title_elem = course.find('h3')
                    if title_elem:
                        title = title_elem.get_text(strip=True)
                        link = course.find('a')
                        url = urljoin("https://www.edx.org", link['href']) if link else ""
                        
                        resources.append({
                            "title": title,
                            "url": url,
                            "platform": "edX",
                            "type": "course",
                            "free": "Free" in title or "free" in title.lower()
                        })
                
                return resources
        except Exception as e:
            print(f"Error searching edX: {e}")
        
        return []
    
    def _search_khan_academy(self, query: str) -> List[Dict[str, Any]]:
        """Search Khan Academy for resources."""
        try:
            url = f"https://www.khanacademy.org/search?page_search_query={query}"
            response = self.session.get(url, timeout=settings.REQUEST_TIMEOUT)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                items = soup.find_all('div', class_='search-result')
                
                resources = []
                for item in items[:3]:
                    title_elem = item.find('h3')
                    if title_elem:
                        title = title_elem.get_text(strip=True)
                        link = item.find('a')
                        url = urljoin("https://www.khanacademy.org", link['href']) if link else ""
                        
                        resources.append({
                            "title": title,
                            "url": url,
                            "platform": "Khan Academy",
                            "type": "tutorial",
                            "free": True  # Khan Academy is always free
                        })
                
                return resources
        except Exception as e:
            print(f"Error searching Khan Academy: {e}")
        
        return []
    
    def _search_freecodecamp(self, query: str) -> List[Dict[str, Any]]:
        """Search freeCodeCamp for resources."""
        try:
            url = f"https://www.freecodecamp.org/news/search/?query={query}"
            response = self.session.get(url, timeout=settings.REQUEST_TIMEOUT)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                articles = soup.find_all('article')
                
                resources = []
                for article in articles[:3]:
                    title_elem = article.find('h2')
                    if title_elem:
                        title = title_elem.get_text(strip=True)
                        link = article.find('a')
                        url = urljoin("https://www.freecodecamp.org", link['href']) if link else ""
                        
                        resources.append({
                            "title": title,
                            "url": url,
                            "platform": "freeCodeCamp",
                            "type": "article",
                            "free": True  # freeCodeCamp is always free
                        })
                
                return resources
        except Exception as e:
            print(f"Error searching freeCodeCamp: {e}")
        
        return []
    
    def _search_w3schools(self, query: str) -> List[Dict[str, Any]]:
        """Search W3Schools for tutorials."""
        try:
            url = f"https://www.w3schools.com/search/search.php?q={query}"
            response = self.session.get(url, timeout=settings.REQUEST_TIMEOUT)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                results = soup.find_all('div', class_='w3-col l6')
                
                resources = []
                for result in results[:3]:
                    title_elem = result.find('h3')
                    if title_elem:
                        title = title_elem.get_text(strip=True)
                        link = result.find('a')
                        url = urljoin("https://www.w3schools.com", link['href']) if link else ""
                        
                        resources.append({
                            "title": title,
                            "url": url,
                            "platform": "W3Schools",
                            "type": "tutorial",
                            "free": True  # W3Schools is always free
                        })
                
                return resources
        except Exception as e:
            print(f"Error searching W3Schools: {e}")
        
        return []
    
    def get_resource_details(self, url: str) -> Dict[str, Any]:
        """
        Get detailed information about a learning resource.
        
        Args:
            url: The resource URL
            
        Returns:
            Dictionary with resource details
        """
        try:
            response = self.session.get(url, timeout=settings.REQUEST_TIMEOUT)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extract title
                title = soup.find('title')
                title_text = title.get_text(strip=True) if title else "Unknown Title"
                
                # Extract description
                description = ""
                meta_desc = soup.find('meta', attrs={'name': 'description'})
                if meta_desc:
                    description = meta_desc.get('content', '')
                
                # Extract estimated duration
                duration = "Unknown"
                duration_elem = soup.find(text=lambda text: text and ('hour' in text.lower() or 'minute' in text.lower()))
                if duration_elem:
                    duration = duration_elem.strip()
                
                return {
                    "title": title_text,
                    "description": description,
                    "url": url,
                    "duration": duration,
                    "platform": self._extract_platform(url)
                }
        except Exception as e:
            print(f"Error getting resource details: {e}")
        
        return {
            "title": "Unknown",
            "description": "",
            "url": url,
            "duration": "Unknown",
            "platform": self._extract_platform(url)
        }
    
    def _extract_platform(self, url: str) -> str:
        """Extract platform name from URL."""
        domain = urlparse(url).netloc
        if "coursera.org" in domain:
            return "Coursera"
        elif "edx.org" in domain:
            return "edX"
        elif "khanacademy.org" in domain:
            return "Khan Academy"
        elif "freecodecamp.org" in domain:
            return "freeCodeCamp"
        elif "w3schools.com" in domain:
            return "W3Schools"
        else:
            return "Other"

# Global web scraper instance
web_scraper = WebScraper()
