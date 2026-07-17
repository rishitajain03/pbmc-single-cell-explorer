import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="PBMC Single-Cell Explorer", layout="wide")

st.title("🧬 PBMC Single-Cell Immune Atlas Explorer")
st.markdown("Interactive exploration of 2,700 peripheral blood immune cells (10x Genomics PBMC 3k dataset)")

# Load data
df = pd.read_csv('pbmc_dashboard_data.csv')

# Sidebar controls
st.sidebar.header("Controls")
marker_genes = ['CD3D', 'CD3E', 'CD14', 'LYZ', 'MS4A1', 'NKG7', 'GNLY', 'FCGR3A', 'MS4A7', 'PPBP']
available_genes = [g for g in marker_genes if g in df.columns]
selected_gene = st.sidebar.selectbox("Color UMAP by gene expression:", ['None (show cell types)'] + available_genes)

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("UMAP: Cell Clusters")
    if selected_gene == 'None (show cell types)':
        fig = px.scatter(df, x='UMAP1', y='UMAP2', color='cell_type',
                          title="Immune Cell Types", hover_data=['cluster'])
    else:
        fig = px.scatter(df, x='UMAP1', y='UMAP2', color=selected_gene,
                          color_continuous_scale='Viridis',
                          title=f"{selected_gene} Expression")
    fig.update_traces(marker=dict(size=5))
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Cell Type Counts")
    counts = df['cell_type'].value_counts()
    st.bar_chart(counts)

st.subheader("Marker Gene Expression by Cell Type")
gene_for_violin = st.selectbox("Select a gene for violin plot:", available_genes)
fig2 = px.violin(df, x='cell_type', y=gene_for_violin, color='cell_type', box=True)
st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
st.markdown("**Data source:** 10x Genomics PBMC 3k (public dataset) | **Pipeline:** Scanpy | Built with Streamlit")