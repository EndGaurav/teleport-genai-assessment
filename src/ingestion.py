import re
from typing import List
from pydantic import BaseModel

class DocumentChunk(BaseModel):
    content: str
    metadata: dict

class TextIngestor:
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def clean_text(self, text: str) -> str:
        # Basic cleaning: remove extra whitespaces
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def segment_text(self, text: str, source_name: str = "unknown") -> List[DocumentChunk]:
        text = self.clean_text(text)
        chunks = []
        
        start = 0
        while start < len(text):
            end = start + self.chunk_size
            chunk_text = text[start:end]
            
            # Try to break at a space to avoid cutting words
            if end < len(text):
                last_space = chunk_text.rfind(' ')
                if last_space != -1:
                    end = start + last_space
                    chunk_text = text[start:end]
            
            chunks.append(DocumentChunk(
                content=chunk_text.strip(),
                metadata={"source": source_name, "start_index": start}
            ))
            
            start = end - self.chunk_overlap
            if start < 0: start = 0
            if end >= len(text): break
            
        return chunks
