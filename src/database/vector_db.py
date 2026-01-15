"""
Vector Database: Store and retrieve PPT style embeddings
"""

from typing import Dict, List, Optional, Any
import os
from pathlib import Path


class VectorDatabase:
    """Manage vector embeddings for style matching"""

    def __init__(
        self,
        persist_directory: str = "./data/chroma_db",
        collection_name: str = "ppt_styles"
    ):
        """
        Initialize Vector Database

        Args:
            persist_directory: Directory to persist the database
            collection_name: Name of the collection
        """
        self.persist_directory = persist_directory
        self.collection_name = collection_name

        # Ensure directory exists
        Path(persist_directory).mkdir(parents=True, exist_ok=True)

        # Initialize ChromaDB
        self.client = self._initialize_client()
        self.collection = self._get_or_create_collection()

        # Initialize embedding model
        self.embedding_model = self._initialize_embedder()

    def _initialize_client(self):
        """Initialize ChromaDB client"""
        try:
            import chromadb

            client = chromadb.PersistentClient(path=self.persist_directory)
            return client

        except ImportError:
            raise ImportError("Install chromadb: pip install chromadb")

    def _get_or_create_collection(self):
        """Get or create collection"""
        try:
            collection = self.client.get_or_create_collection(
                name=self.collection_name,
                metadata={"description": "PPT style embeddings"}
            )
            return collection

        except Exception as e:
            raise Exception(f"Failed to create collection: {str(e)}")

    def _initialize_embedder(self):
        """Initialize embedding model"""
        try:
            from sentence_transformers import SentenceTransformer

            # Use multilingual model for Korean support
            model = SentenceTransformer('paraphrase-multilingual-mpnet-base-v2')
            return model

        except ImportError:
            raise ImportError("Install sentence-transformers: pip install sentence-transformers")

    def add_style(
        self,
        style_id: str,
        features: Dict,
        metadata: Dict
    ) -> bool:
        """
        Add a style to the database

        Args:
            style_id: Unique identifier for the style
            features: Extracted features from PPT
            metadata: Additional metadata (company, type, etc.)

        Returns:
            Success status
        """
        try:
            # Convert features to text description
            description = self._features_to_text(features)

            # Generate embedding
            embedding = self.embedding_model.encode(description).tolist()

            # Store in ChromaDB
            self.collection.add(
                embeddings=[embedding],
                documents=[description],
                metadatas=[metadata],
                ids=[style_id]
            )

            return True

        except Exception as e:
            print(f"Error adding style: {str(e)}")
            return False

    def _features_to_text(self, features: Dict) -> str:
        """Convert feature dictionary to text description"""
        parts = []

        # Layout info
        if 'layouts' in features:
            layout_info = features['layouts']
            parts.append(f"레이아웃: {len(layout_info)}개 슬라이드")

        # Color info
        if 'primary_colors' in features:
            colors = [c['hex'] for c in features['primary_colors']]
            parts.append(f"주요 색상: {', '.join(colors)}")

        # Font info
        if 'primary_font' in features:
            font = features['primary_font']['name']
            parts.append(f"주요 폰트: {font}")

        # Typography
        if 'common_sizes' in features:
            sizes = features['common_sizes']
            parts.append(f"제목 크기: {sizes.get('title', 'N/A')}pt")
            parts.append(f"본문 크기: {sizes.get('body', 'N/A')}pt")

        return " | ".join(parts)

    def search_similar(
        self,
        query: str,
        top_k: int = 3,
        filter_metadata: Optional[Dict] = None
    ) -> List[Dict]:
        """
        Search for similar styles

        Args:
            query: Search query (text description or requirements)
            top_k: Number of results to return
            filter_metadata: Metadata filters (e.g., {"company": "ABC Corp"})

        Returns:
            List of similar styles with metadata
        """
        try:
            # Generate query embedding
            query_embedding = self.embedding_model.encode(query).tolist()

            # Search
            where_clause = filter_metadata if filter_metadata else None

            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k,
                where=where_clause
            )

            # Format results
            formatted_results = []
            for i in range(len(results['ids'][0])):
                formatted_results.append({
                    'id': results['ids'][0][i],
                    'metadata': results['metadatas'][0][i],
                    'distance': results['distances'][0][i] if 'distances' in results else None,
                    'description': results['documents'][0][i]
                })

            return formatted_results

        except Exception as e:
            print(f"Error searching: {str(e)}")
            return []

    def get_style_by_id(self, style_id: str) -> Optional[Dict]:
        """Get style by ID"""
        try:
            result = self.collection.get(
                ids=[style_id],
                include=['embeddings', 'documents', 'metadatas']
            )

            if result['ids']:
                return {
                    'id': result['ids'][0],
                    'metadata': result['metadatas'][0],
                    'description': result['documents'][0]
                }

            return None

        except Exception as e:
            print(f"Error getting style: {str(e)}")
            return None

    def update_style(
        self,
        style_id: str,
        metadata: Dict
    ) -> bool:
        """Update style metadata"""
        try:
            self.collection.update(
                ids=[style_id],
                metadatas=[metadata]
            )
            return True

        except Exception as e:
            print(f"Error updating style: {str(e)}")
            return False

    def delete_style(self, style_id: str) -> bool:
        """Delete style"""
        try:
            self.collection.delete(ids=[style_id])
            return True

        except Exception as e:
            print(f"Error deleting style: {str(e)}")
            return False

    def list_all_styles(
        self,
        limit: int = 100,
        offset: int = 0
    ) -> List[Dict]:
        """List all styles"""
        try:
            result = self.collection.get(
                limit=limit,
                offset=offset,
                include=['metadatas', 'documents']
            )

            styles = []
            for i in range(len(result['ids'])):
                styles.append({
                    'id': result['ids'][i],
                    'metadata': result['metadatas'][i],
                    'description': result['documents'][i]
                })

            return styles

        except Exception as e:
            print(f"Error listing styles: {str(e)}")
            return []

    def get_stats(self) -> Dict:
        """Get database statistics"""
        try:
            count = self.collection.count()

            return {
                'total_styles': count,
                'collection_name': self.collection_name,
                'persist_directory': self.persist_directory
            }

        except Exception as e:
            print(f"Error getting stats: {str(e)}")
            return {}


# Example usage
if __name__ == "__main__":
    # Example: Initialize and add a style
    # db = VectorDatabase()
    #
    # features = {
    #     'primary_colors': [{'hex': '#1F4788'}],
    #     'primary_font': {'name': '맑은 고딕'},
    #     'common_sizes': {'title': 44, 'body': 18}
    # }
    #
    # metadata = {
    #     'company': 'Tech Corp',
    #     'type': 'report',
    #     'created_date': '2026-01-15'
    # }
    #
    # db.add_style('style_001', features, metadata)
    #
    # # Search
    # results = db.search_similar("기술 보고서 스타일", top_k=3)
    # print(results)

    print("VectorDatabase module loaded successfully")
