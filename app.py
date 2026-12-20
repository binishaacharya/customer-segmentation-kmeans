import streamlit as st
import plotly.graph_objects as go
from segments import analyze

st.set_page_config(page_title="Customer segments · The Bini’s", layout="wide")
colors = ["#AD3B60","#28796F","#765AA2","#BA691E","#32669F","#92452B","#578431","#BF6F95","#587887","#554232"]
models, tests = st.cache_data(show_spinner=False)(analyze)()
st.markdown("<b style='letter-spacing:3px;color:#99425A'>THE BINI’S　 /　 RETAIL ANALYTICS</b>", unsafe_allow_html=True)
left, right = st.columns([3,1])
left.title("Customer segments")
left.write("Explore how spending scores vary across annual income levels.")
k = right.slider("Number of clusters (K)", 2, 10, 5)
df, stats = models[k]
best = int(tests.Silhouette.idxmax())
for col, (title, value) in zip(st.columns(4), [
    ("Customers", len(df)), ("Mean annual income", f"${df.Income.mean():.1f}k"),
    ("Mean spending score", f"{df.Score.mean():.1f} / 100"),
    ("Silhouette score", f"{tests.loc[k,'Silhouette']:.3f}")]):
    col.metric(title, value, border=True)

def show(fig, height, x, y):
    fig.update_layout(height=height, margin=dict(l=12,r=16,t=12,b=12),
                      xaxis_title=x, yaxis_title=y, legend=dict(orientation="h",y=1.13),
                      font=dict(color="#49303D"), paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)")
    fig.update_xaxes(gridcolor="#EEE4E6")
    fig.update_yaxes(gridcolor="#EEE4E6")
    st.plotly_chart(fig, width="stretch", theme=None, config={"displaylogo":False})

overview, diagnostics, records = st.tabs(["Segments", "Choosing K", "Customer data"])
with overview:
    plot, panel = st.columns([2,1], gap="large")
    with panel:
        st.subheader("Segment profile")
        g = st.selectbox("Highlight a group", list(stats.index), index=int(stats.Customers.argmax()), key=f"group{k}")
        s = stats.loc[g]
        st.markdown(f"**{int(s.Customers)} customers** · {s.Customers/len(df):.1%} of the sample")
        st.write(f"Annual income averages ${s.Income:.1f}k. The mean spending score is {s.Score:.1f}, a difference of {s.Score-df.Score.mean():+.1f} points from the sample mean.")
        if k == 5:
            st.info(dict(A="High spending scores at lower incomes. Test whether repeat visits explain the scores.",
                         B="Lower incomes and lower scores. Test a small introductory offer before scaling it.",
                         C="The largest group sits near the middle of both measures. Use it as a baseline for comparisons.",
                         D="Income is close to E’s, but spending scores are much higher. Compare purchase frequency across the two groups.",
                         E="High income and low scores. Investigate shopping preferences before assuming price is the barrier.")[g])
        st.caption("Group letters follow mean income and can change when K changes.")
    with plot:
        fig = go.Figure()
        for name, color in zip(stats.index, colors):
            sub = df[df.Group == name]
            fig.add_scatter(x=sub.Income,y=sub.Score,mode="markers",name=name,
                            marker=dict(size=11 if name==g else 8,color=color,opacity=1 if name==g else .52),
                            text=sub.CustomerID,hovertemplate="Customer %{text}<br>Income $%{x}k<br>Score %{y}<extra>"+name+"</extra>")
        fig.add_scatter(x=stats.Income,y=stats.Score,mode="markers",name="Centers",
                        marker=dict(symbol="diamond",size=11,color="#392432",line=dict(width=1.5,color="white")))
        show(fig,400,"Annual income ($ thousands)","Spending score (1–100)")
    st.dataframe(stats.rename(columns={"Income":"Mean income ($k)", "Score":"Mean score"}).round(2),width="stretch")
with diagnostics:
    st.subheader(f"K = {best} gives the clearest separation by silhouette score")
    st.write("The elbow chart shows how tightly customers group around their centers. Look for the point where adding another group brings a smaller improvement.")
    for col, metric in zip(st.columns(2),["Inertia","Silhouette"]):
        with col:
            st.markdown("**Elbow curve**" if metric=="Inertia" else "**Silhouette score**")
            vals=tests[metric].dropna()
            fig=go.Figure(go.Scatter(x=vals.index,y=vals,mode="lines+markers",line_color=colors[0]))
            fig.add_scatter(x=[k],y=[vals[k]],mode="markers",marker=dict(size=14,color=colors[1]))
            fig.update_layout(showlegend=False)
            fig.update_xaxes(dtick=1)
            show(fig,300,"Clusters",metric)
    st.caption("Green marks your selection. Silhouette ranges from −1 to 1. Higher values indicate better separation. It requires at least two groups.")
    st.write("K-Means uses standardized income and spending score only. Age and gender are excluded. Spending scores are ratings, not purchase amounts.")
with records:
    chosen=st.multiselect("Filter groups (leave blank for all)",stats.index.tolist())
    out=df.loc[df.Group.isin(chosen) if chosen else slice(None),["CustomerID","Group","Income","Score"]].rename(columns={"Income":"Annual income ($k)","Score":"Spending score"})
    st.dataframe(out,hide_index=True,width="stretch")
    st.download_button(f"Download {len(out)} rows as CSV",out.to_csv(index=False),f"segments-k{k}.csv","text/csv")
