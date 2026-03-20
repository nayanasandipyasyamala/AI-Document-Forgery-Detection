import json


class FieldDetector:

    def __init__(self):
        pass


    def load_annotations(self, annotation_path):

        with open(annotation_path, "r") as f:
            data = json.load(f)

        return data["form"]


    def extract_fields(self, form_data):

        id_to_text = {}
        fields = {}

        # Map id → text
        for item in form_data:
            id_to_text[item["id"]] = item["text"]

        # Find question-answer pairs
        for item in form_data:

            if item["label"] == "question":

                question_text = item["text"].replace(":", "").strip()

                for link in item["linking"]:

                    question_id, answer_id = link

                    if answer_id in id_to_text:

                        answer_text = id_to_text[answer_id]

                        fields[question_text] = answer_text

        return fields