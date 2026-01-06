"""
Data Preprocessing Module for RAG Complaint Analysis

This module provides utility functions for cleaning and preprocessing
consumer complaint narratives.
"""

import re
import pandas as pd
from typing import List, Optional


def clean_text(text: str) -> str:
    """
    Clean and normalize complaint narrative text.
    
    Steps:
    1. Convert to lowercase
    2. Remove special characters (keep alphanumeric and basic punctuation)
    3. Remove extra whitespace
    4. Remove common boilerplate phrases
    
    Args:
        text: Raw complaint narrative text
        
    Returns:
        Cleaned and normalized text
    """
    if pd.isna(text) or text == '':
        return ''
    
    # Convert to string and lowercase
    text = str(text).lower()
    
    # Remove common boilerplate phrases
    boilerplate_patterns = [
        r'i am writing to file a complaint',
        r'i am filing this complaint',
        r'this is a complaint about',
        r'xxxx',  # Common redaction marker
        r'xx/xx/xxxx',  # Date redaction
    ]
    
    for pattern in boilerplate_patterns:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE)
    
    # Remove URLs
    text = re.sub(r'http\S+|www\S+', '', text)
    
    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)
    
    # Remove special characters but keep basic punctuation
    text = re.sub(r'[^a-z0-9\s.,!?\-]', ' ', text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Strip leading/trailing whitespace
    text = text.strip()
    
    return text


def filter_by_products(
    df: pd.DataFrame,
    products: List[str],
    product_column: str = 'Product'
) -> pd.DataFrame:
    """
    Filter dataframe to include only specified products.
    
    Args:
        df: Input dataframe
        products: List of product names to filter for
        product_column: Name of the product column
        
    Returns:
        Filtered dataframe
    """
    pattern = '|'.join(products)
    mask = df[product_column].str.contains(pattern, case=False, na=False)
    return df[mask].copy()


def remove_empty_narratives(
    df: pd.DataFrame,
    narrative_column: str = 'Consumer complaint narrative'
) -> pd.DataFrame:
    """
    Remove records with null or empty narratives.
    
    Args:
        df: Input dataframe
        narrative_column: Name of the narrative column
        
    Returns:
        Filtered dataframe
    """
    # Remove null values
    df_filtered = df[df[narrative_column].notna()].copy()
    
    # Remove empty strings
    df_filtered = df_filtered[df_filtered[narrative_column].str.strip() != '']
    
    return df_filtered


def preprocess_complaints(
    df: pd.DataFrame,
    target_products: Optional[List[str]] = None,
    narrative_column: str = 'Consumer complaint narrative',
    product_column: str = 'Product'
) -> pd.DataFrame:
    """
    Complete preprocessing pipeline for complaint data.
    
    Args:
        df: Input dataframe
        target_products: List of products to filter for (optional)
        narrative_column: Name of the narrative column
        product_column: Name of the product column
        
    Returns:
        Preprocessed dataframe with cleaned narratives
    """
    df_processed = df.copy()
    
    # Filter by products if specified
    if target_products:
        df_processed = filter_by_products(df_processed, target_products, product_column)
        print(f"After product filtering: {len(df_processed):,} records")
    
    # Remove empty narratives
    df_processed = remove_empty_narratives(df_processed, narrative_column)
    print(f"After removing empty narratives: {len(df_processed):,} records")
    
    # Clean narratives
    df_processed['cleaned_narrative'] = df_processed[narrative_column].apply(clean_text)
    
    # Remove any that became empty after cleaning
    df_processed = df_processed[df_processed['cleaned_narrative'] != '']
    print(f"After text cleaning: {len(df_processed):,} records")
    
    # Add metadata
    df_processed['narrative_word_count'] = df_processed[narrative_column].apply(
        lambda x: len(str(x).split())
    )
    df_processed['cleaned_word_count'] = df_processed['cleaned_narrative'].apply(
        lambda x: len(x.split())
    )
    df_processed['cleaned_char_count'] = df_processed['cleaned_narrative'].apply(len)
    
    return df_processed


def get_preprocessing_stats(df_original: pd.DataFrame, df_processed: pd.DataFrame) -> dict:
    """
    Generate statistics about the preprocessing results.
    
    Args:
        df_original: Original dataframe
        df_processed: Processed dataframe
        
    Returns:
        Dictionary with preprocessing statistics
    """
    stats = {
        'original_records': len(df_original),
        'processed_records': len(df_processed),
        'records_removed': len(df_original) - len(df_processed),
        'removal_percentage': ((len(df_original) - len(df_processed)) / len(df_original) * 100),
        'avg_word_count': df_processed['cleaned_word_count'].mean(),
        'median_word_count': df_processed['cleaned_word_count'].median(),
        'min_word_count': df_processed['cleaned_word_count'].min(),
        'max_word_count': df_processed['cleaned_word_count'].max(),
    }
    
    return stats
