"""
Test script to verify SkillNavigator setup.
"""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.append(str(project_root))

def test_imports():
    """Test if all modules can be imported successfully."""
    print("🧪 Testing SkillNavigator imports...")
    
    try:
        # Test config imports
        from config.settings import settings
        print("✅ Config module imported successfully")
        
        # Test database imports
        from database.models import db_manager
        print("✅ Database module imported successfully")
        
        # Test LLM client imports
        from utils.llm_client import llm_client
        print("✅ LLM client imported successfully")
        
        # Test web scraper imports
        from tools.web_scraper import web_scraper
        print("✅ Web scraper imported successfully")
        
        # Test agent imports
        from agents.career_advisor_agent import CareerAdvisorAgent
        from agents.learning_path_agent import LearningPathAgent
        from agents.job_market_analyst_agent import JobMarketAnalystAgent
        print("✅ Agent modules imported successfully")
        
        # Test crew imports
        from agents.skillnavigator_crew import skillnavigator_crew
        print("✅ Crew module imported successfully")
        
        # Test frontend imports
        from frontend.ui_components import render_header
        print("✅ Frontend module imported successfully")
        
        print("\n🎉 All imports successful! SkillNavigator is ready to use.")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_environment():
    """Test environment configuration."""
    print("\n🔧 Testing environment configuration...")
    
    try:
        from config.settings import settings
        
        if settings.GROQ_API_KEY:
            print("✅ Groq API key found")
        else:
            print("⚠️  Groq API key not found - please set it in .env file")
        
        print(f"✅ Model: {settings.GROQ_MODEL}")
        print(f"✅ Database: {settings.DATABASE_URL}")
        print(f"✅ App: {settings.APP_NAME} v{settings.APP_VERSION}")
        
        return True
        
    except Exception as e:
        print(f"❌ Environment test failed: {e}")
        return False

def test_database():
    """Test database initialization."""
    print("\n🗄️  Testing database...")
    
    try:
        from database.models import db_manager
        
        # Test database connection
        session_id = "test_session_123"
        success = db_manager.create_session(
            session_id, 
            "Python programming", 
            "Data science", 
            "Become a data scientist"
        )
        
        if success:
            print("✅ Database connection successful")
            
            # Test session retrieval
            session = db_manager.get_session(session_id)
            if session:
                print("✅ Session storage/retrieval working")
            else:
                print("❌ Session retrieval failed")
        else:
            print("❌ Database session creation failed")
        
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🚀 SkillNavigator Setup Test")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_imports),
        ("Environment Test", test_environment),
        ("Database Test", test_database)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n📋 Running {test_name}...")
        result = test_func()
        results.append((test_name, result))
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 Overall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("\n🎉 All tests passed! SkillNavigator is ready to run.")
        print("\nTo start the application, run:")
        print("  streamlit run main.py")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")

if __name__ == "__main__":
    main()
