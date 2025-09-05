import streamlit as st
from datetime import datetime
from typing import Dict, Any
from langchain_core.messages import HumanMessage

from launch_lens_agent import agent

# Page configuration
st.set_page_config(
    page_title="Launch Lens AI - Startup Validation",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 4rem;
        font-weight: 800;
        background: linear-gradient(45deg, #1f77b4, #ff7f0e, #2ca02c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin: 1rem 0 0.5rem 0;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
        font-family: 'Arial', sans-serif;
    }
    .subtitle {
        text-align: center;
        font-size: 1.3rem;
        color: #ff7f0e;
        margin-bottom: 1rem;
        font-weight: 500;
        text-shadow: 0 1px 2px rgba(0,0,0,0.1);
    }
    .banner-container {
        background: linear-gradient(135deg, rgba(31,119,180,0.1) 0%, rgba(255,127,14,0.1) 100%);
        padding: 0rem 2rem;
        border-radius: 20px;
        margin-bottom: 1.5rem;
        border: 1px solid rgba(31,119,180,0.2);
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .validation-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
    .metric-card {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        margin: 0.5rem 0;
    }
    .progress-bar {
        background-color: #1f77b4;
        height: 4px;
        border-radius: 2px;
    }
    .rocket-emoji {
        font-size: 5rem;
        animation: float 3s ease-in-out infinite;
        display: inline-block;
    }
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables"""
    if 'validation_results' not in st.session_state:
        st.session_state.validation_results = None
    if 'validation_history' not in st.session_state:
        st.session_state.validation_history = []
    if 'agent' not in st.session_state:
        st.session_state.agent = None

def get_agent():
    """Get the validation agent"""
    if st.session_state.agent is None:
        with st.spinner("Initializing AI agent..."):
            st.session_state.agent = agent
    return st.session_state.agent

def run_validation(startup_idea: str, agent) -> Dict[str, Any]:
    """Run startup validation using the agent"""
    config = {"configurable": {"thread_id": f"streamlit_session_{datetime.now().isoformat()}"}}
    
    # Create the validation prompt
    validation_prompt = f"""
    Validate this startup idea: {startup_idea}
    
    Please provide a comprehensive analysis including:
    1. Market opportunity assessment
    2. Competitive landscape analysis
    3. Technical feasibility
    4. Business model viability
    5. Risk assessment
    6. Key recommendations
    
    Structure your response with clear sections and actionable insights.
    """
    
    response = agent.invoke(
        {"messages": [HumanMessage(content=validation_prompt)]},
        config
    )
    
    return {
        "idea": startup_idea,
        "timestamp": datetime.now(),
        "full_response": response["messages"][-1].content,
        "analysis": parse_validation_response(response["messages"][-1].content)
    }

def parse_validation_response(response: str) -> Dict[str, str]:
    """Parse the validation response into structured sections"""
    sections = {
        "market_opportunity": "",
        "competitive_landscape": "",
        "technical_feasibility": "",
        "business_model": "",
        "risk_assessment": "",
        "recommendations": ""
    }
    
    # Simple parsing - in a real app, you'd want more sophisticated NLP
    current_section = None
    lines = response.split('\n')
    
    for line in lines:
        line = line.strip()
        if any(keyword in line.lower() for keyword in ['market', 'opportunity']):
            current_section = 'market_opportunity'
        elif any(keyword in line.lower() for keyword in ['competitor', 'competitive', 'competition']):
            current_section = 'competitive_landscape'
        elif any(keyword in line.lower() for keyword in ['technical', 'feasibility', 'technology']):
            current_section = 'technical_feasibility'
        elif any(keyword in line.lower() for keyword in ['business model', 'monetization', 'revenue']):
            current_section = 'business_model'
        elif any(keyword in line.lower() for keyword in ['risk', 'challenge', 'threat']):
            current_section = 'risk_assessment'
        elif any(keyword in line.lower() for keyword in ['recommend', 'suggestion', 'advice']):
            current_section = 'recommendations'
        
        if current_section and line:
            sections[current_section] += line + " "
    
    # If parsing fails, put everything in recommendations
    if not any(sections.values()):
        sections['recommendations'] = response
    
    return sections

def display_validation_results(results: Dict[str, Any]):
    """Display validation results in a structured format"""
    st.markdown("## 📊 Validation Results")
    
    # Basic info
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(f"**Startup Idea:** {results['idea']}")
    with col2:
        st.markdown(f"**Analyzed:** {results['timestamp'].strftime('%Y-%m-%d %H:%M')}")
    
    st.markdown("---")
    
    # Display the full AI response as markdown
    st.markdown(results['full_response'])

def main():
    """Main Streamlit app"""
    initialize_session_state()
    
    # Header with improved banner
    st.markdown("""
    <div class='banner-container'>
        <div style='text-align: center;'>
            <span class='rocket-emoji'>🚀</span>
        </div>
        <h1 class='main-header'>Launch Lens AI</h1>
        <p class='subtitle'>AI-Powered Startup Idea Validation</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("## ℹ️ About Launch Lens AI")
        
        st.markdown("""
        **Launch Lens AI** is an AI-powered startup validation tool that helps entrepreneurs 
        make data-driven decisions about their business ideas.
        
        ### 🎯 Features
        - **Market Research**: Real-time analysis using Tavily search
        - **Competitor Analysis**: Comprehensive competitive landscape  
        - **Technical Feasibility**: Technology and implementation analysis
        - **Business Model Validation**: Revenue streams and monetization
        - **Risk Assessment**: Challenges and mitigation strategies
        
        ### 🛠️ Technology Stack
        - **AI Framework**: LangChain + LangGraph
        - **Search Engine**: Tavily API for real-time data
        - **Language Models**: OpenAI, Google Gemini, and more
        - **Frontend**: Streamlit for interactive web interface
        - **Package Management**: UV for fast Python dependencies
        """)
        
        # System info
        with st.expander("🔧 System Information"):
            st.markdown(f"""
            - **Streamlit Version**: {st.__version__}
            - **Agent Status**: {'✅ Ready' if st.session_state.agent else '❌ Not Initialized'}
            - **Total Validations**: {len(st.session_state.validation_history)}
            """)
    
    # Main content
    st.markdown("### Enter Your Startup Idea")
    
    # Initialize idea in session state if not exists
    if 'current_idea' not in st.session_state:
        st.session_state.current_idea = ""
    
    # Example ideas
    st.markdown("💡 **Try these examples:**")
    col1, col2, col3 = st.columns(3)
    
    examples = [
        "A CodeReview Agent that reviews your code in each PR",
        "AI-powered meal planning app for dietary restrictions",
        "Blockchain-based supply chain transparency platform"
    ]
    
    for i, example in enumerate(examples):
        with [col1, col2, col3][i]:
            if st.button(example, key=f"example_{i}"):
                st.session_state.current_idea = example
                st.rerun()
    
    # Idea input
    startup_idea = st.text_area(
        "Describe your startup idea in detail:",
        value=st.session_state.current_idea,
        placeholder="e.g., A mobile app that uses AI to help people learn new languages through conversation with virtual native speakers...",
        height=150,
        key="idea_input"
    )
    
    # Update session state when text area changes
    if startup_idea != st.session_state.current_idea:
        st.session_state.current_idea = startup_idea
    
    # Validation button
    if st.button("🚀 Validate My Idea", type="primary", disabled=not startup_idea.strip()):
        if startup_idea.strip():
            try:
                validation_agent = get_agent()
                
                with st.spinner("🤖 AI is analyzing your startup idea..."):
                    progress_bar = st.progress(0)
                    for i in range(100):
                        progress_bar.progress(i + 1)
                        if i < 50:
                            continue  # Simulate processing time
                    
                    results = run_validation(startup_idea.strip(), validation_agent)
                    st.session_state.validation_results = results
                    st.session_state.validation_history.append(results)
                    
                    st.success("✅ Validation complete!")
                    st.rerun()
            
            except Exception as e:
                st.error(f"❌ Error during validation: {str(e)}")
                st.error("Please check your API keys and configuration.")
    
    # Display results
    if st.session_state.validation_results:
        display_validation_results(st.session_state.validation_results)

if __name__ == "__main__":
    main()