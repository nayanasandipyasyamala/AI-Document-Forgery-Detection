import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from pipeline.forgery_pipeline import ForgeryPipeline


pipeline = ForgeryPipeline()

result = pipeline.run("dataset/synthetic_docs/synthetic_0.png")

print("Document Status:", result)