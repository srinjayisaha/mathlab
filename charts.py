"""Shared Plotly styling for MathLab's light interface."""
def style_chart(fig, x_title=None, y_title=None, height=300):
    fig.update_layout(
        paper_bgcolor="#F8F9FC", plot_bgcolor="#FFFFFF", font=dict(color="#172C49",size=13),
        height=height, margin=dict(l=12,r=12,t=20,b=12),
        xaxis=dict(title=x_title,gridcolor="#E6EBF1",zerolinecolor="#B7C3D1"),
        yaxis=dict(title=y_title,gridcolor="#E6EBF1",zerolinecolor="#B7C3D1"),
        legend=dict(orientation="h",yanchor="bottom",y=1.02,x=0),
    )
    return fig
