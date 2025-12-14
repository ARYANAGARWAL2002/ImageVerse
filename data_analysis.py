import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
from wordcloud import WordCloud
import re
from collections import Counter

def show_data_dashboard():
    st.title("📊 Data Insights")
    st.markdown("A visual overview of feature usage, OCR analysis, and compression trends across the app.")
    st.markdown("---")

    # Load from SQLite
    try:
        conn = sqlite3.connect("user_history.db")
        df = pd.read_sql_query("SELECT * FROM history", conn)
    except Exception as e:
        st.error("❌ Failed to load data.")
        st.exception(e)
        return

    if df.empty:
        st.warning("No user data available.")
        return

    # Preprocess
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.dropna(subset=['feature_used'])

    # --- Section: Raw Data
    with st.container():
        st.subheader("📋 Recent Entries")
        preview_cols = [col for col in ['username', 'feature_used', 'caption', 'ocr_text', 'original_size', 'compressed_size'] if col in df.columns]
        st.dataframe(df[preview_cols].tail(10), use_container_width=True)

    st.markdown("---")

    # --- Section: Feature Usage
    with st.container():
        st.subheader("📌 Feature Usage Overview")
        feature_counts = df['feature_used'].value_counts()

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Bar Chart**")
            st.bar_chart(feature_counts)

        with col2:
            st.markdown("**Pie Chart**")
            fig, ax = plt.subplots(figsize=(4, 4))
            ax.pie(feature_counts, labels=feature_counts.index, autopct='%1.1f%%', startangle=90)
            ax.axis('equal')
            st.pyplot(fig)

    st.markdown("---")

    # --- Section: Word Cloud
    if df['caption'].notnull().any():
        st.subheader("🧠 Word Cloud from Captions")
        text = " ".join(df['caption'].dropna().astype(str).tolist())
        if text.strip():
            wordcloud = WordCloud(width=800, height=300, background_color='white').generate(text)
            st.image(wordcloud.to_array(), use_container_width=True)

    st.markdown("---")

    # --- Feature Usage Heatmap
    st.subheader("🔥 Feature Usage Heatmap (Users × Features)")
    pivot = df.pivot_table(index='username', columns='feature_used', aggfunc='size', fill_value=0)
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.heatmap(pivot, annot=True, fmt="d", cmap="YlGnBu", cbar=False, linewidths=0.5, ax=ax)
    ax.set_title("Heatmap of Feature Usage")
    st.pyplot(fig)

    st.markdown("---")

    # --- Caption Analysis ---
    df_caption = df[df['feature_used'] == 'Image Captioner'].copy()
    df_caption['caption_length'] = df_caption['caption'].dropna().apply(lambda x: len(x.split()))

    if not df_caption.empty:
        st.subheader("📝 Caption Length Distribution")
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.hist(df_caption['caption_length'], bins=15, color='skyblue', edgecolor='black')
        ax.set_xlabel("Words per Caption")
        ax.set_ylabel("Frequency")
        ax.set_title("Distribution of Caption Lengths")
        st.pyplot(fig)

        st.markdown("---")
        st.subheader("📊 Most Common Words in Captions")
        all_captions = " ".join(df_caption['caption'].dropna().astype(str).tolist()).lower()
        tokens = re.findall(r'\b[a-z]{3,}\b', all_captions)
        word_freq = Counter(tokens).most_common(15)

        if word_freq:
            words, freqs = zip(*word_freq)
            fig, ax = plt.subplots(figsize=(8, 3))
            ax.bar(words, freqs, color='coral')
            ax.set_ylabel("Frequency")
            ax.set_xlabel("Words")
            ax.set_title("🔥 Top Words in Captions")
            ax.tick_params(axis='x', rotation=45)
            st.pyplot(fig)
        else:
            st.info("Not enough caption data to extract frequent words.")

    st.markdown("---")

    # --- OCR Analysis ---
    if 'ocr_text' in df.columns and df['ocr_text'].notnull().any():
        st.subheader("🔍 OCR Word Count Distribution")
        df['ocr_word_count'] = df['ocr_text'].dropna().apply(lambda x: len(x.split()))

        fig, ax = plt.subplots(figsize=(8, 3))
        ax.hist(df['ocr_word_count'], bins=20, color='#29b6f6', edgecolor='black')
        ax.set_xlabel("Words per OCR Result")
        ax.set_ylabel("Frequency")
        st.pyplot(fig)

        st.markdown("---")
        st.subheader("📊 OCR Word Count vs Image Size (Box Plot)")

        if 'original_size' in df.columns:
            df_ocr = df.dropna(subset=['ocr_text', 'original_size']).copy()
            df_ocr['ocr_word_count'] = df_ocr['ocr_text'].apply(lambda x: len(x.split()))
            bins = [0, 50000, 100000, float('inf')]
            labels = ['Small', 'Medium', 'Large']
            df_ocr['size_category'] = pd.cut(df_ocr['original_size'], bins=bins, labels=labels)

            fig, ax = plt.subplots(figsize=(8, 4))
            sns.boxplot(data=df_ocr, x='size_category', y='ocr_word_count', palette='Set2', ax=ax)
            ax.set_title("📦 OCR Word Count by Image Size Category")
            ax.set_xlabel("Image Size Category")
            ax.set_ylabel("Words Detected by OCR")
            st.pyplot(fig)

    st.markdown("---")

    # --- Compression Metrics
    if 'original_size' in df.columns and 'compressed_size' in df.columns:
        df = df.dropna(subset=['original_size', 'compressed_size'])

        if not df.empty:
            df['compression_ratio'] = df['compressed_size'] / df['original_size']
            df['storage_saved'] = df['original_size'] - df['compressed_size']

            st.subheader("📜 Compression Ratio Over Time")
            fig, ax = plt.subplots(figsize=(8, 3))
            ax.plot(df['timestamp'], df['compression_ratio'], marker='o', linestyle='-', color='darkorange')
            ax.set_ylabel("Compressed / Original Size")
            ax.set_xlabel("Timestamp")
            ax.grid(True)
            st.pyplot(fig)

            st.markdown("---")

            st.subheader("📉 Original vs Compressed File Sizes (Top 10)")
            df_comp = df[df['feature_used'] == 'Image Compression'].copy()

            if not df_comp.empty:
                df_comp['storage_saved'] = df_comp['original_size'] - df_comp['compressed_size']
                top_n = df_comp.sort_values("storage_saved", ascending=False).head(10)
                labels = top_n['username'].astype(str) + " (" + top_n.index.astype(str) + ")"

                x = range(len(top_n))
                width = 0.35

                fig, ax = plt.subplots(figsize=(10, 4))
                ax.bar([i - width/2 for i in x], top_n['original_size'], width, label='Original', color='gray')
                ax.bar([i + width/2 for i in x], top_n['compressed_size'], width, label='Compressed', color='blue')

                ax.set_ylabel("File Size (bytes)")
                ax.set_xlabel("Entries (User + Index)")
                ax.set_title("📜 Compression Results for Top 10 Entries")
                ax.set_xticks(list(x))
                ax.set_xticklabels(labels, rotation=45, ha='right')
                ax.legend()
                ax.grid(True)
                st.pyplot(fig)

            else:
                st.info("No Image Compression entries found.")

    st.success("✅ Dashboard rendered successfully!")
