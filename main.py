import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# Page configuration - MUST BE FIRST
st.set_page_config(
    page_title="Dragon's Might: Global Military Intelligence Dashboard",
    page_icon="🐉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with military/cyberpunk aesthetic
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap');

:root {
    --primary: #ff2a2a;
    --secondary: #00d4ff;
    --accent: #ffd700;
    --dark: #0a0e17;
    --panel: #151b26;
}

.stApp {
    background: linear-gradient(135deg, #0a0e17 0%, #1a1f2e 100%);
    color: #e0e0e0;
    font-family: 'Rajdhani', sans-serif;
}

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif;
    text-transform: uppercase;
    letter-spacing: 2px;
}

.metric-card {
    background: linear-gradient(135deg, rgba(255,42,42,0.1) 0%, rgba(0,212,255,0.05) 100%);
    border: 1px solid rgba(255,42,42,0.3);
    border-radius: 15px;
    padding: 20px;
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.metric-card::before {
    content: '';
    position: absolute;
    top: -2px; left: -2px; right: -2px; bottom: -2px;
    background: linear-gradient(45deg, #ff2a2a, #00d4ff, #ff2a2a);
    z-index: -1;
    border-radius: 15px;
    opacity: 0;
    transition: opacity 0.3s;
}

.metric-card:hover::before {
    opacity: 1;
}

.metric-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 30px rgba(255,42,42,0.3);
}

.china-highlight {
    background: linear-gradient(90deg, rgba(255,215,0,0.2), rgba(255,42,42,0.2));
    border-left: 4px solid #ffd700;
    padding: 20px;
    margin: 20px 0;
    border-radius: 0 15px 15px 0;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(21,27,38,0.8);
    padding: 10px;
    border-radius: 10px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 8px;
    color: #00d4ff;
    font-family: 'Orbitron', sans-serif;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #ff2a2a, #ff6b6b) !important;
    color: white !important;
    border-color: #ff2a2a !important;
    box-shadow: 0 0 20px rgba(255,42,42,0.5);
}

div[data-testid="stMetricValue"] {
    font-family: 'Orbitron', sans-serif;
    font-size: 2rem;
    font-weight: 900;
    background: linear-gradient(45deg, #ff2a2a, #ffd700);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.tech-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 15px;
    margin-top: 20px;
}

.tech-item {
    background: rgba(0,212,255,0.1);
    border: 1px solid rgba(0,212,255,0.3);
    padding: 15px;
    border-radius: 10px;
    font-family: 'Orbitron', sans-serif;
    text-align: center;
    position: relative;
    overflow: hidden;
}

.tech-item::after {
    content: '◆';
    position: absolute;
    top: 5px;
    right: 10px;
    color: #00d4ff;
    opacity: 0.5;
}

.comparison-slider {
    background: linear-gradient(90deg, #1e3a8a 0%, #ff2a2a 100%);
    height: 40px;
    border-radius: 20px;
    position: relative;
    margin: 20px 0;
}

/* Animated background effect */
@keyframes pulse {
    0%, 100% { opacity: 0.4; }
    50% { opacity: 0.8; }
}

.animated-bg {
    position: fixed;
    top: 0; left: 0; width: 100%; height: 100%;
    background: 
        radial-gradient(circle at 20% 50%, rgba(255,42,42,0.1) 0%, transparent 50%),
        radial-gradient(circle at 80% 80%, rgba(0,212,255,0.1) 0%, transparent 50%);
    z-index: -1;
    animation: pulse 10s ease-in-out infinite;
}
</style>
""", unsafe_allow_html=True)

# Military Data - 2025/2026 Global Firepower Index
military_data = {
    'Country': ['United States', 'Russia', 'China', 'India', 'South Korea', 
                'United Kingdom', 'France', 'Japan', 'Turkey', 'Italy', 
                'Germany', 'Pakistan', 'Brazil', 'Israel', 'Iran'],
    'Power_Index': [0.0744, 0.0788, 0.0788, 0.1184, 0.1656, 
                    0.1785, 0.1878, 0.1839, 0.1902, 0.2164,
                    0.2876, 0.1699, 0.1435, 0.2596, 0.2512],
    'Active_Personnel': [1328000, 1320000, 2035000, 1455550, 600000,
                        144400, 270000, 247000, 355200, 165500,
                        183000, 654000, 360000, 169500, 575000],
    'Total_Personnel': [2127000, 3570000, 3045000, 5137000, 3800000,
                       215050, 474750, 317600, 890700, 359550,
                       619000, 1540000, 2100000, 646000, 1750000],
    'Defense_Budget_B': [895, 126, 267, 75, 50, 71.5, 63.7, 57, 47, 30, 56, 10.4, 20, 24, 25],
    'Aircraft_Carriers': [11, 1, 3, 2, 0, 2, 1, 0, 0, 2, 0, 0, 1, 0, 0],
    'Tanks': [5500, 12000, 5870, 4614, 2600, 227, 406, 1004, 2220, 200, 
              328, 3742, 469, 1370, 4079],
    'Aircraft_Total': [13000, 4200, 3300, 2200, 1400, 700, 1000, 1400, 1000, 850,
                      600, 1400, 700, 600, 550],
    'Submarines': [71, 58, 61, 18, 22, 10, 9, 23, 12, 8, 6, 8, 7, 5, 19],
    'Nuclear_Warheads': [3708, 5580, 500, 160, 0, 225, 290, 0, 0, 0, 0, 165, 0, 90, 0]
}

df = pd.DataFrame(military_data)

# Header Section with Cinematic Title
st.markdown("""
<div style="text-align: center; padding: 40px 0; position: relative;">
    <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); 
                width: 600px; height: 200px; background: radial-gradient(ellipse, rgba(255,42,42,0.2) 0%, transparent 70%); 
                z-index: 0;"></div>
    <h1 style="font-size: 4rem; margin-bottom: 0; position: relative; z-index: 1; text-shadow: 0 0 40px rgba(255,42,42,0.5);">
        DRAGON'S <span style="color: #ffd700;">MIGHT</span>
    </h1>
    <p style="font-size: 1.2rem; color: #00d4ff; letter-spacing: 8px; margin-top: 10px; font-family: 'Orbitron';">
        GLOBAL MILITARY INTELLIGENCE DASHBOARD • 2025
    </p>
    <div style="width: 200px; height: 2px; background: linear-gradient(90deg, transparent, #ff2a2a, transparent); margin: 20px auto;"></div>
</div>
""", unsafe_allow_html=True)

# Create tabs for different views
tab1, tab2, tab3, tab4, tab5 = st.tabs(["🌏 Global Overview", "🇨🇳 China Deep Dive", "⚔️ Compare Powers", "📊 Force Analysis", "🎯 Strategic Intelligence"])

with tab1:
    st.markdown('<div class="china-highlight">', unsafe_allow_html=True)
    st.markdown("""
    ### World Military Power Index 2025
    *Lower Power Index = Stronger Military*
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Animated ranking visualization
        fig_ranking = go.Figure()
        
        colors = ['#ffd700' if country == 'China' else '#ff2a2a' if country == 'United States' else '#00d4ff' if country == 'Russia' else '#666' 
                  for country in df['Country']]
        
        fig_ranking.add_trace(go.Bar(
            y=df['Country'],
            x=df['Power_Index'],
            orientation='h',
            marker=dict(
                color=colors,
                line=dict(color='rgba(255,255,255,0.2)', width=2)
            ),
            text=[f'{x:.4f}' for x in df['Power_Index']],
            textposition='outside',
            textfont=dict(family='Orbitron', size=12, color='white')
        ))
        
        fig_ranking.update_layout(
            title=dict(
                text='GLOBAL FIREPOWER INDEX 2025<br><sub>China Ranked #3 (Tied with Russia)</sub>',
                font=dict(family='Orbitron', size=24, color='#ffd700'),
                x=0.5
            ),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(
                title=dict(
                    text='Power Index (Lower is Better)',
                    font=dict(color='#00d4ff')
                ),
                gridcolor='rgba(255,255,255,0.1)',
                zerolinecolor='rgba(255,255,255,0.2)'
            ),
            yaxis=dict(
                gridcolor='rgba(255,255,255,0.1)',
                autorange='reversed',
                tickfont=dict(size=14)
            ),
            font=dict(family='Rajdhani', color='white'),
            height=600,
            margin=dict(l=150)
        )
        
        st.plotly_chart(fig_ranking, use_container_width=True)
    
    with col2:
        st.markdown("""
        <div style="background: rgba(255,215,0,0.1); border: 1px solid #ffd700; border-radius: 15px; padding: 20px; margin-bottom: 20px;">
            <h3 style="color: #ffd700; margin-top: 0;">🏆 TOP TIER</h3>
            <p style="font-size: 0.9rem; margin: 5px 0;"><strong>1. USA (0.0744)</strong><br>Unmatched global projection</p>
            <p style="font-size: 0.9rem; margin: 5px 0;"><strong>2. Russia (0.0788)</strong><br>Massive nuclear/ground forces</p>
            <p style="font-size: 0.9rem; margin: 5px 0; color: #ffd700;"><strong>3. CHINA (0.0788)</strong><br>World's largest navy by tonnage</p>
        </div>
        
        <div style="background: rgba(0,212,255,0.1); border: 1px solid #00d4ff; border-radius: 15px; padding: 20px;">
            <h3 style="color: #00d4ff; margin-top: 0;">📈 KEY INSIGHT</h3>
            <p>China has achieved numerical parity with Russia while rapidly closing the gap with US technological superiority. The PLA now fields the world's largest standing army (2.03M active) and navy by vessel count.</p>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    st.markdown("""
    <div style="background: linear-gradient(90deg, #de2910, #ff6b6b); padding: 30px; border-radius: 20px; margin-bottom: 30px; position: relative; overflow: hidden;">
        <div style="position: absolute; top: -50%; right: -10%; width: 300px; height: 300px; background: radial-gradient(circle, rgba(255,215,0,0.3) 0%, transparent 70%);"></div>
        <h1 style="color: #ffde00; margin: 0; font-size: 3rem; text-shadow: 2px 2px 4px rgba(0,0,0,0.5);">PEOPLE'S LIBERATION ARMY</h1>
        <p style="color: white; font-size: 1.2rem; margin: 10px 0 0 0; font-family: 'Orbitron';">人民解放军 • WORLD'S LARGEST MILITARY FORCE</p>
    </div>
    """, unsafe_allow_html=True)
    
    # China Stats Grid
    china_data = df[df['Country'] == 'China'].iloc[0]
    
    cols = st.columns(4)
    metrics = [
        ("Active Personnel", f"{china_data['Active_Personnel']:,}", " troops"),
        ("Defense Budget", f"${china_data['Defense_Budget_B']}", " Billion"),
        ("Total Ships", "841", " vessels"),
        ("Nuclear Warheads", "~500", " (Estimated)")
    ]
    
    for col, (label, value, suffix) in zip(cols, metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size: 0.9rem; color: #00d4ff; margin-bottom: 5px;">{label}</div>
                <div style="font-size: 2rem; font-weight: 900; color: #ffd700; font-family: 'Orbitron';">{value}</div>
                <div style="font-size: 0.8rem; color: #888;">{suffix}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # China Force Composition Radar Chart
        categories = ['Personnel', 'Ground Forces', 'Navy', 'Air Force', 'Nuclear', 'Budget', 'Technology']
        
        china_values = [95, 85, 90, 75, 60, 70, 80]  # Relative scores 0-100
        usa_values = [70, 80, 95, 95, 95, 100, 100]
        
        fig_radar = go.Figure()
        
        fig_radar.add_trace(go.Scatterpolar(
            r=usa_values + [usa_values[0]],
            theta=categories + [categories[0]],
            fill='toself',
            name='USA',
            line_color='#00d4ff',
            fillcolor='rgba(0,212,255,0.2)'
        ))
        
        fig_radar.add_trace(go.Scatterpolar(
            r=china_values + [china_values[0]],
            theta=categories + [categories[0]],
            fill='toself',
            name='China',
            line_color='#ff2a2a',
            fillcolor='rgba(255,42,42,0.3)'
        ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    gridcolor='rgba(255,255,255,0.2)'
                ),
                bgcolor='rgba(0,0,0,0.3)'
            ),
            showlegend=True,
            title=dict(text='Military Capability Comparison<br>China vs United States', font=dict(color='white')),
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            legend=dict(
                orientation='h',
                yanchor='bottom',
                y=-0.2,
                xanchor='center',
                x=0.5
            )
        )
        
        st.plotly_chart(fig_radar, use_container_width=True)
    
    with col2:
        st.markdown("""
        <div style="background: rgba(255,42,42,0.1); border-left: 4px solid #ff2a2a; padding: 20px; border-radius: 0 15px 15px 0;">
            <h3 style="color: #ff2a2a; margin-top: 0;">⚡ PLA MODERNIZATION PRIORITIES</h3>
            <ul style="list-style: none; padding-left: 0;">
                <li style="margin: 10px 0; padding-left: 20px; position: relative;">
                    <span style="position: absolute; left: 0; color: #ffd700;">▸</span>
                    <strong>Navy Expansion:</strong> 3 aircraft carriers operational, 4th under construction
                </li>
                <li style="margin: 10px 0; padding-left: 20px; position: relative;">
                    <span style="position: absolute; left: 0; color: #ffd700;">▸</span>
                    <strong>Hypersonic Weapons:</strong> DF-17 and DF-27 glide vehicles deployed
                </li>
                <li style="margin: 10px 0; padding-left: 20px; position: relative;">
                    <span style="position: absolute; left: 0; color: #ffd700;">▸</span>
                    <strong>J-20 Stealth:</strong> 200+ 5th generation fighters in service
                </li>
                <li style="margin: 10px 0; padding-left: 20px; position: relative;">
                    <span style="position: absolute; left: 0; color: #ffd700;">▸</span>
                    <strong>Space/Cyber:</strong> Strategic Support Force established 2015
                </li>
            </ul>
        </div>
        
        <div style="margin-top: 20px; background: rgba(0,212,255,0.1); padding: 15px; border-radius: 10px; border: 1px solid rgba(0,212,255,0.3);">
            <h4 style="color: #00d4ff; margin-top: 0;">🎯 2027 GOALS</h4>
            <p style="font-size: 0.9rem; margin: 5px 0;">According to Pentagon reports, China aims to achieve "strategic decisive victory" capability over Taiwan by 2027, with modernization focused on:</p>
            <p style="font-size: 0.85rem; color: #ffd700; margin: 5px 0;">• Joint island landing capabilities<br>
            • Anti-access/area denial (A2/AD)<br>
            • Nuclear triad completion</p>
        </div>
        """, unsafe_allow_html=True)

with tab3:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 30px;">
        <h2 style="color: #ffd700; font-family: 'Orbitron';">⚔️ STRATEGIC COMPARISON MATRIX</h2>
        <p style="color: #888;">Select nations to analyze relative military strengths</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Multi-select comparison
    available_countries = df['Country'].tolist()
    default_selection = ['China', 'United States', 'Russia', 'India']
    
    selected = st.multiselect(
        "Select Military Powers to Compare",
        available_countries,
        default=default_selection,
        help="Choose up to 5 nations for detailed comparison"
    )
    
    if len(selected) > 0:
        comparison_df = df[df['Country'].isin(selected)].copy()
        
        # Create comparison metrics
        metrics_to_compare = ['Active_Personnel', 'Defense_Budget_B', 'Tanks', 'Aircraft_Total', 'Submarines', 'Aircraft_Carriers']
        metric_names = ['Active Personnel', 'Defense Budget ($B)', 'Main Battle Tanks', 'Total Aircraft', 'Submarines', 'Aircraft Carriers']
        
        # Normalize for spider chart
        fig_compare = make_subplots(
            rows=2, cols=3,
            subplot_titles=metric_names,
            specs=[[{'type': 'bar'}, {'type': 'bar'}, {'type': 'bar'}],
                   [{'type': 'bar'}, {'type': 'bar'}, {'type': 'bar'}]],
            vertical_spacing=0.15,
            horizontal_spacing=0.1
        )
        
        colors = ['#ff2a2a', '#00d4ff', '#ffd700', '#00ff88', '#ff00ff', '#ffa500']
        
        for idx, (metric, name) in enumerate(zip(metrics_to_compare, metric_names)):
            row = idx // 3 + 1
            col = idx % 3 + 1
            
            for i, country in enumerate(selected):
                value = comparison_df[comparison_df['Country'] == country][metric].values[0]
                color = '#ffd700' if country == 'China' else colors[i % len(colors)]
                
                fig_compare.add_trace(
                    go.Bar(
                        x=[country],
                        y=[value],
                        name=country,
                        marker_color=color,
                        showlegend=(idx == 0),
                        text=[f'{value:,}'],
                        textposition='outside',
                        textfont=dict(size=10)
                    ),
                    row=row, col=col
                )
        
        fig_compare.update_layout(
            height=800,
            title_text="FORCE COMPARISON DASHBOARD",
            title_font=dict(size=24, family='Orbitron', color='#ffd700'),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            showlegend=True,
            legend=dict(
                orientation='h',
                yanchor='bottom',
                y=1.02,
                xanchor='center',
                x=0.5,
                font=dict(size=12)
            )
        )
        
        for i in range(1, 7):
            fig_compare.update_xaxes(gridcolor='rgba(255,255,255,0.1)', row=(i-1)//3+1, col=(i-1)%3+1)
            fig_compare.update_yaxes(gridcolor='rgba(255,255,255,0.1)', row=(i-1)//3+1, col=(i-1)%3+1)
        
        st.plotly_chart(fig_compare, use_container_width=True)
        
        # Detailed comparison table
        st.markdown("### 📋 Detailed Statistics")
        
        display_df = comparison_df[['Country', 'Power_Index', 'Active_Personnel', 'Defense_Budget_B', 'Nuclear_Warheads']].copy()
        display_df.columns = ['Country', 'Power Index', 'Active Personnel', 'Defense Budget ($B)', 'Nuclear Warheads']
        
        # Highlight China
        def highlight_china(row):
            if row['Country'] == 'China':
                return ['background: linear-gradient(90deg, rgba(255,215,0,0.3), transparent)'] * len(row)
            return [''] * len(row)
        
        st.dataframe(
            display_df.style.apply(highlight_china, axis=1),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("Please select at least one country to analyze.")

with tab4:
    st.markdown("""
    <div style="background: linear-gradient(90deg, #1a1f2e, #2d3748); padding: 20px; border-radius: 15px; margin-bottom: 20px;">
        <h3 style="color: #00d4ff; margin: 0;">🛡️ FORCE STRUCTURE ANALYSIS</h3>
        <p style="color: #aaa; margin: 10px 0 0 0;">Deep dive into specific military branches and capabilities</p>
    </div>
    """, unsafe_allow_html=True)
    
    branch = st.selectbox(
        "Select Military Branch",
        ["Naval Forces", "Air Power", "Ground Forces", "Strategic Forces", "Economic/Logistics"],
        index=0
    )
    
    if branch == "Naval Forces":
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Naval comparison
            naval_data = df.nlargest(10, 'Aircraft_Carriers')[['Country', 'Aircraft_Carriers', 'Submarines']].copy()
            naval_data = naval_data.sort_values('Aircraft_Carriers', ascending=True)
            
            fig_naval = go.Figure()
            
            fig_naval.add_trace(go.Bar(
                y=naval_data['Country'],
                x=naval_data['Aircraft_Carriers'],
                name='Aircraft Carriers',
                orientation='h',
                marker=dict(color='#00d4ff', line=dict(color='white', width=1)),
                text=naval_data['Aircraft_Carriers'],
                textposition='outside'
            ))
            
            fig_naval.add_trace(go.Bar(
                y=naval_data['Country'],
                x=naval_data['Submarines'],
                name='Submarines',
                orientation='h',
                marker=dict(color='#ff2a2a', line=dict(color='white', width=1)),
                text=naval_data['Submarines'],
                textposition='outside'
            ))
            
            fig_naval.update_layout(
                title='Blue Water Capabilities: Carriers vs Submarines',
                barmode='group',
                height=500,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='center', x=0.5)
            )
            
            st.plotly_chart(fig_naval, use_container_width=True)
        
        with col2:
            st.markdown("""
            <div style="background: rgba(255,42,42,0.1); border: 1px solid #ff2a2a; padding: 20px; border-radius: 15px;">
                <h4 style="color: #ff2a2a;">🚢 CHINA'S NAVY (PLAN)</h4>
                <p style="font-size: 0.9rem;"><strong>World's Largest by Hull Count</strong></p>
                <ul style="font-size: 0.85rem; padding-left: 20px;">
                    <li>3 Aircraft Carriers (Type 001, 002, 003)</li>
                    <li>53 Destroyers (Type 055 Renhai class)</li>
                    <li>46 Frigates</li>
                    <li>61 Submarines (6 nuclear ballistic)</li>
                    <li>Total Tonnage: 3.19M tonnes</li>
                </ul>
                <div style="margin-top: 15px; padding-top: 15px; border-top: 1px solid rgba(255,255,255,0.2);">
                    <p style="font-size: 0.8rem; color: #ffd700;"><strong>Strategy:</strong> Transition from coastal defense to "far seas protection"</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    elif branch == "Air Power":
        # Air force visualization
        air_data = df.nlargest(10, 'Aircraft_Total')[['Country', 'Aircraft_Total']].sort_values('Aircraft_Total', ascending=True)
        
        fig_air = px.bar(
            air_data,
            x='Aircraft_Total',
            y='Country',
            orientation='h',
            color='Country',
            color_discrete_map={'China': '#ff2a2a', 'United States': '#00d4ff', 'Russia': '#ffd700'},
            title='Total Military Aircraft Inventory (Fighters, Bombers, Transports, Helicopters)'
        )
        
        fig_air.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            showlegend=False,
            height=500
        )
        
        st.plotly_chart(fig_air, use_container_width=True)
        
        st.info("""
        **China's Air Force (PLAAF)** operates approximately 3,300 aircraft including:
        - 200+ Chengdu J-20 (5th gen stealth)
        - 500+ Su-27/J-11 variants (4th gen)
        - 200+ J-10 (light multirole)
        - Growing drone fleet including GJ-11 stealth UCAV
        """)

with tab5:
    st.markdown("""
    <div style="text-align: center; padding: 40px; background: radial-gradient(circle at center, rgba(255,42,42,0.2) 0%, transparent 70%); border-radius: 20px; margin-bottom: 30px;">
        <h2 style="color: #ffd700; font-family: 'Orbitron'; text-shadow: 0 0 20px rgba(255,215,0,0.5);">🎯 STRATEGIC ASSESSMENT</h2>
        <p style="font-size: 1.1rem; color: #ccc;">Comprehensive analysis of global military balance</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Geopolitical analysis
    cols = st.columns(3)
    
    analyses = [
        {
            "title": "🇨🇳 CHINA'S RISE",
            "color": "#ff2a2a",
            "content": "China has achieved parity with Russia (#2/#3) and is rapidly closing the gap with the US. With 2M active personnel, largest navy by ship count, and massive defense industrial base, the PLA represents the fastest military modernization in history."
        },
        {
            "title": "🇺🇸 US SUPREMACY",
            "color": "#00d4ff",
            "content": "Despite China's growth, the US maintains unmatched global power projection with 11 nuclear carriers, 750+ overseas bases, and $895B budget. Technological superiority in stealth, space, and cyber remains the decisive edge."
        },
        {
            "title": "⚖️ GLOBAL BALANCE",
            "color": "#ffd700",
            "content": "The world is transitioning from unipolar to multipolar military competition. Regional powers (India, SK, Japan) are arming rapidly while nuclear modernization creates new deterrence complexities."
        }
    ]
    
    for col, analysis in zip(cols, analyses):
        with col:
            st.markdown(f"""
            <div style="background: rgba(0,0,0,0.4); border-top: 4px solid {analysis['color']}; padding: 25px; border-radius: 0 0 15px 15px; height: 100%;">
                <h4 style="color: {analysis['color']}; margin-top: 0; font-family: 'Orbitron';">{analysis['title']}</h4>
                <p style="font-size: 0.95rem; line-height: 1.6; color: #ddd;">{analysis['content']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Nuclear triad visualization
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("### ☢️ Nuclear Triad Capabilities")
    
    nuclear_powers = df[df['Nuclear_Warheads'] > 0].copy()
    
    fig_nuke = go.Figure()
    
    fig_nuke.add_trace(go.Scatter(
        x=nuclear_powers['Defense_Budget_B'],
        y=nuclear_powers['Nuclear_Warheads'],
        mode='markers+text',
        marker=dict(
            size=nuclear_powers['Active_Personnel']/50000,
            color=nuclear_powers['Power_Index'],
            colorscale='RdYlBu',
            showscale=True,
            line=dict(color='white', width=2)
        ),
        text=nuclear_powers['Country'],
        textposition='top center',
        hovertemplate='<b>%{text}</b><br>Warheads: %{y}<br>Budget: $%{x}B<br>Personnel: ' + nuclear_powers['Active_Personnel'].astype(str) + '<extra></extra>'
    ))
    
    fig_nuke.update_layout(
        title='Nuclear Arsenal vs Defense Spending (Bubble size = Active Personnel)',
        xaxis_title='Defense Budget (Billions USD)',
        yaxis_title='Nuclear Warheads (Estimated)',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        height=500
    )
    
    st.plotly_chart(fig_nuke, use_container_width=True)

# Footer
st.markdown("""
<div style="margin-top: 50px; padding: 30px; background: rgba(0,0,0,0.5); border-top: 1px solid rgba(255,255,255,0.1); text-align: center;">
    <p style="color: #666; font-size: 0.8rem; margin: 0;">
        Data Sources: Global Firepower Index 2025 | IISS Military Balance | SIPRI | U.S. DoD Reports<br>
        <span style="color: #444;">Visualization powered by Streamlit & Plotly • Tactical Interface Design</span>
    </p>
</div>
""", unsafe_allow_html=True)