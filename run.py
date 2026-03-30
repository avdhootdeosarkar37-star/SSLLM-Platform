import os
import sys

# Add backend directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app import app

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🎓 SSLLM Platform - Engineering Student Guidance System")
    print("=" * 60)
    print("\n📌 Server Information:")
    print("   • URL: http://localhost:5000")
    print("   • Environment: Development")
    print("\n🔑 Login Credentials:")
    print("   • Student: rahul_patil / pass123")
    print("   • Student 2: priya_sharma / pass123")
    print("   • Admin: admin / admin123")
    print("\n📚 Features:")
    print("   • Semester-wise Guidance")
    print("   • Progress Tracking")
    print("   • AI Mentor Chat")
    print("   • Learning Resources")
    print("   • Admin Panel")
    print("\n" + "=" * 60)
    print("🚀 Server starting... Press Ctrl+C to stop\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)