from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean
from datetime import datetime

Base = declarative_base()


class Author(Base):
    __tablename__ = "authors"
    id = Column(Integer, primary_key=True)
    scholar_id = Column(String(255), unique=True, nullable=True)
    name = Column(String(512), nullable=False)
    total_citations = Column(Integer, default=0)
    h_index = Column(Integer, default=0)
    i10_index = Column(Integer, default=0)
    last_updated = Column(DateTime, default=datetime.utcnow)

    publications = relationship("Publication", back_populates="author", cascade="all, delete-orphan")


class Publication(Base):
    __tablename__ = "publications"
    id = Column(Integer, primary_key=True)
    author_id = Column(Integer, ForeignKey("authors.id"), nullable=False)
    title = Column(Text, nullable=False)
    year = Column(Integer)
    citations = Column(Integer, default=0)  # ← keep as int
    bib_url = Column(Text)
    doi = Column(String(255))
    coauthors = Column(Text)
    scopus_verified = Column(Boolean, default=False)
    fetched_at = Column(DateTime, default=datetime.utcnow)

    author = relationship("Author", back_populates="publications")
    cited_papers = relationship("Citation", back_populates="publication", cascade="all, delete-orphan")  # ✅ renamed


class Citation(Base):
    __tablename__ = "citations"
    id = Column(Integer, primary_key=True)
    publication_id = Column(Integer, ForeignKey("publications.id"), nullable=False)
    title = Column(Text, nullable=False)
    year = Column(Integer)
    citing_authors = Column(Text)
    cited_at = Column(DateTime, default=datetime.utcnow)

    publication = relationship("Publication", back_populates="cited_papers")  # ✅ updated name