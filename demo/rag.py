"""RAG brand voice : embeddings multilingues (e5) + base vectorielle ChromaDB.

La base de connaissances contient deux types de documents :
- des sections de la charte éditoriale (règles de ton, règles par réseau) ;
- des posts déjà validés, utilisés comme exemples few-shot pour le réseau ciblé.
"""
import json
import re
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

HERE = Path(__file__).parent
KB = HERE / "knowledge_base"
MODEL_NAME = "intfloat/multilingual-e5-small"


class BrandVoiceRAG:
    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME)
        client = chromadb.PersistentClient(path=str(HERE / "chroma"))
        # Réindexation à chaque démarrage : la base est petite et reste ainsi synchronisée avec les fichiers.
        try:
            client.delete_collection("brand_voice")
        except Exception:
            pass
        self.col = client.create_collection("brand_voice", metadata={"hnsw:space": "cosine"})
        self._index()

    # e5 attend les préfixes « passage: » pour les documents et « query: » pour les requêtes.
    def _embed(self, texts, kind):
        return self.model.encode([f"{kind}: {t}" for t in texts], normalize_embeddings=True).tolist()

    def _index(self):
        ids, docs, metas = [], [], []
        charte = (KB / "charte_editoriale.md").read_text(encoding="utf-8")
        for i, section in enumerate(re.split(r"\n(?=## )", charte)):
            if section.startswith("## "):
                title = section.splitlines()[0][3:].strip()
                ids.append(f"charte-{i}")
                docs.append(section.strip())
                metas.append({"type": "charte", "source": f"Charte — {title}", "reseau": "tous"})
        posts = json.loads((KB / "posts_valides.json").read_text(encoding="utf-8"))
        for i, p in enumerate(posts):
            ids.append(f"post-{i}")
            docs.append(f"Sujet : {p['sujet']}\n{p['texte']}")
            metas.append({"type": "post", "source": f"Post validé {p['reseau']} — {p['sujet']}",
                          "reseau": p["reseau"], "sujet": p["sujet"], "texte": p["texte"]})
        self.col.add(ids=ids, documents=docs, metadatas=metas, embeddings=self._embed(docs, "passage"))

    def _query(self, query, k, where):
        res = self.col.query(query_embeddings=self._embed([query], "query"), n_results=k, where=where)
        out = []
        for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
            out.append({"text": doc, "score": round(1 - dist, 3), **meta})
        return out

    def brand_context(self, query: str, k: int = 3) -> list[dict]:
        """Les k règles de charte les plus proches du sujet (par le sens, pas par les mots)."""
        return self._query(query, k, {"type": "charte"})

    def few_shots(self, query: str, network: str, k: int = 2) -> list[dict]:
        """Les k posts validés du réseau ciblé les plus proches du sujet."""
        return self._query(query, k, {"$and": [{"type": "post"}, {"reseau": network}]})
