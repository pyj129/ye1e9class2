import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Trigonometric Function Transformation", layout="wide")

st.title("📐 Trigonometric Function: Parallel Translation and Transformation")
st.markdown("General form: $y = a f(b(x - m)) + n$")

st.sidebar.header("🎯 Select Function")
func_type = st.sidebar.radio(
    "Choose function",
    ["sin(x)", "cos(x)"],
    key="func_type"
)

st.sidebar.header("🎚️ Parameters")

a = st.sidebar.slider(
    "$a$ (Amplitude)",
    min_value=-3.0,
    max_value=3.0,
    value=1.0,
    step=0.5,
    help="Controls amplitude. Negative values flip the graph."
)

b = st.sidebar.slider(
    "$b$ (Period Coefficient)",
    min_value=0.5,
    max_value=4.0,
    value=1.0,
    step=0.5,
    help="Period = 2π/b"
)

m_steps = np.array([-np.pi, -5*np.pi/6, -2*np.pi/3, -np.pi/2, -np.pi/3, -np.pi/6, 0, 
                     np.pi/6, np.pi/3, np.pi/2, 2*np.pi/3, 5*np.pi/6, np.pi])
m_idx = st.sidebar.slider(
    "$m$ (Horizontal Shift)",
    min_value=0,
    max_value=len(m_steps) - 1,
    value=6,
    step=1,
    help="Shift along x-axis"
)
m = m_steps[m_idx]

n = st.sidebar.slider(
    "$n$ (Vertical Shift)",
    min_value=-3.0,
    max_value=3.0,
    value=0.0,
    step=0.5,
    help="Shift along y-axis"
)


def format_pi_label(x):
    """Convert x value to multiples of π"""
    if x == 0:
        return "0"
    elif x == np.pi:
        return "π"
    elif x == -np.pi:
        return "-π"
    
    coefficient = x / np.pi
    if abs(coefficient - round(coefficient)) < 1e-10:
        coef = int(round(coefficient))
        if coef == 1:
            return "π"
        elif coef == -1:
            return "-π"
        else:
            return f"{coef}π"
    
    for denom in [2, 3, 4, 6, 8]:
        numer = round(coefficient * denom)
        if abs(coefficient - numer/denom) < 1e-10:
            if numer == 1:
                return f"π/{denom}"
            elif numer == -1:
                return f"-π/{denom}"
            else:
                return f"{numer}π/{denom}"
    
    return f"{x:.2f}"


x_min, x_max = -2*np.pi, 2*np.pi
x = np.linspace(x_min, x_max, 1000)

if func_type == "sin(x)":
    y_base = np.sin(x)
    func_name = r"\sin"
else:
    y_base = np.cos(x)
    func_name = r"\cos"

y_transformed = a * (np.sin(b * (x - m)) if func_type == "sin(x)" else np.cos(b * (x - m))) + n

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=x,
    y=y_base,
    mode='lines',
    name=f'Base: $y = {func_name}(x)$',
    line=dict(color='gray', width=1.5, dash='dash'),
    opacity=0.6,
    hovertemplate='<b>Base</b><br>x: %{x:.3f}<br>y: %{y:.3f}<extra></extra>'
))

color = '#2E86AB' if func_type == "sin(x)" else '#A23B72'
fig.add_trace(go.Scatter(
    x=x,
    y=y_transformed,
    mode='lines',
    name='Transformed',
    line=dict(color=color, width=4),
    hovertemplate='<b>Transformed</b><br>x: %{x:.3f}<br>y: %{y:.3f}<extra></extra>'
))

pi_ticks = [-2*np.pi, -3*np.pi/2, -np.pi, -np.pi/2, 0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]
pi_labels = [format_pi_label(x) for x in pi_ticks]

fig.update_layout(
    title={
        'text': f'<b>$y = a {func_name}(b(x - m)) + n$</b><br><sub>Base (dashed) vs Transformed (solid)</sub>',
        'x': 0.5,
        'xanchor': 'center'
    },
    xaxis=dict(
        title='$x$ (radians)',
        showgrid=True,
        gridwidth=1,
        gridcolor='lightgray',
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor='black',
        tickvals=pi_ticks,
        ticktext=pi_labels,
        range=[x_min, x_max]
    ),
    yaxis=dict(
        title='$y$',
        showgrid=True,
        gridwidth=1,
        gridcolor='lightgray',
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor='black',
        range=[-5, 5]
    ),
    hovermode='x unified',
    legend=dict(
        x=0.02,
        y=0.98,
        bgcolor='rgba(255, 255, 255, 0.8)',
        bordercolor='black',
        borderwidth=1
    ),
    template='plotly_white',
    height=600,
    font=dict(size=12)
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📝 Function Equation")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"**$a$ (Amplitude)**")
    st.markdown(f"### {a}")

with col2:
    st.markdown(f"**$b$ (Period)**")
    st.markdown(f"### {b}")

with col3:
    m_display = format_pi_label(m) if m != 0 else "0"
    st.markdown(f"**$m$ (x-shift)**")
    st.markdown(f"### {m_display}")

with col4:
    st.markdown(f"**$n$ (y-shift)**")
    st.markdown(f"### {n}")

m_disp = format_pi_label(m)

st.markdown(f"### General Form")
st.markdown(f"$$y = a {func_name}(b(x - m)) + n = {a} {func_name}({b}(x - {m_disp})) + {n}$$")

st.markdown(f"### Expanded Form")
st.markdown(f"$$y = {a} {func_name}({b}x - {b * m:.4f}) + {n}$$")

st.markdown("---")
st.subheader("🔍 Key Properties")

period = 2 * np.pi / b
max_value = abs(a) + n
min_value = -abs(a) + n

metric_col1, metric_col2, metric_col3 = st.columns(3)

with metric_col1:
    st.metric(
        label="📊 Period",
        value=f"{period:.4f}",
        delta=f"= 2π/{b} ≈ {period/np.pi:.2f}π",
        delta_color="off"
    )

with metric_col2:
    st.metric(
        label="📈 Maximum",
        value=f"{max_value:.2f}",
        delta=f"= |{a}| + {n}",
        delta_color="off"
    )

with metric_col3:
    st.metric(
        label="📉 Minimum",
        value=f"{min_value:.2f}",
        delta=f"= -|{a}| + {n}",
        delta_color="off"
    )

shift_col1, shift_col2 = st.columns(2)

with shift_col1:
    direction = "right" if m > 0 else "left" if m < 0 else "no shift"
    st.info(f"""
    **→ Horizontal Shift**
    - {format_pi_label(m)} ({direction})
    - Distance: {abs(m)/np.pi:.4f}π
    """)

with shift_col2:
    direction = "up" if n > 0 else "down" if n < 0 else "no shift"
    st.success(f"""
    **↑ Vertical Shift**
    - {n} ({direction})
    - Center line: $y = {n}$
    """)

st.markdown("---")
st.subheader("💡 Learning Guide")

with st.expander("📖 Understanding Parameters"):
    st.markdown("""
    - **$a$ (Amplitude)**: Determines the range of the function.
        - $|a| > 1$: vertical stretch
        - $0 < |a| < 1$: vertical compression
        - $a < 0$: reflection
    
    - **$b$ (Period Coefficient)**: Affects the period.
        - Period = $\\frac{2\\pi}{b}$
        - $b > 1$: horizontal compression (shorter period)
        - $0 < b < 1$: horizontal stretch (longer period)
    
    - **$m$ (Horizontal Shift)**: Moves graph left/right.
        - $m > 0$: shift right
        - $m < 0$: shift left
    
    - **$n$ (Vertical Shift)**: Moves graph up/down.
        - $n > 0$: shift up
        - $n < 0$: shift down
    """)

with st.expander("🎯 Practice Problems"):
    st.markdown("""
    **Problem 1**: Find period, max, and min of $y = 2\\sin(x - \\frac{\\pi}{3}) + 1$.
    - Hint: $a = 2$, $b = 1$, $m = \\frac{\\pi}{3}$, $n = 1$
    
    **Problem 2**: Transform $y = \\cos(2x)$ by shifting right $\\frac{\\pi}{4}$ and up 2 units.
    - Hint: $m = \\frac{\\pi}{4}$, $n = 2$
    
    **Problem 3**: Create a function with max = 4 and min = 0 by adjusting sliders.
    - Hint: How should you set $a$ and $n$?
    """)