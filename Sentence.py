import spacy
from markdown_it import MarkdownIt

# -----------------------------
# CONFIG
# -----------------------------
INPUT_FILE = r"C:\Users\himan\Downloads\unstructured_notes.md"
OUTPUT_FILE = r"C:\Users\himan\Documents\md_sentence_chunks.txt"

# -----------------------------
# LOAD SPACY MODEL
# -----------------------------
nlp = spacy.load("en_core_web_sm")

# -----------------------------
# MARKDOWN PARSER
# -----------------------------
def extract_blocks(md_text):
    md = MarkdownIt()
    tokens = md.parse(md_text)

    blocks = []
    current_text = []
    current_heading = None

    for token in tokens:
        if token.type == "heading_open":
            if current_text:
                blocks.append(("text", current_heading, " ".join(current_text)))
                current_text = []

        elif token.type == "inline":
            if token.map and token.map[0] is not None:
                if current_heading is None:
                    current_heading = token.content
                else:
                    current_text.append(token.content)

        elif token.type == "table_open":
            if current_text:
                blocks.append(("text", current_heading, " ".join(current_text)))
                current_text = []

            blocks.append(("table", current_heading, "TABLE_DETECTED"))

    if current_text:
        blocks.append(("text", current_heading, " ".join(current_text)))

    return blocks


# -----------------------------
# SENTENCE SPLITTING
# -----------------------------
def split_sentences(text):
    doc = nlp(text)
    return [sent.text.strip() for sent in doc.sents if sent.text.strip()]


# -----------------------------
# MAIN PROCESS
# -----------------------------
def process_markdown(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    blocks = extract_blocks(md_text)

    all_chunks = []

    for block_type, heading, content in blocks:
        if block_type == "text":
            sentences = split_sentences(content)

            for sent in sentences:
                chunk = f"[Heading: {heading}]\n{sent}"
                all_chunks.append(chunk)

        elif block_type == "table":
            all_chunks.append(f"[Heading: {heading}]\n[TABLE CONTENT - HANDLE SEPARATELY]")

    # -----------------------------
    # WRITE OUTPUT
    # -----------------------------
    with open(output_path, "w", encoding="utf-8") as f:
        for i, chunk in enumerate(all_chunks, 1):
            f.write(f"Chunk {i}:\n{chunk}\n\n")

    print(f"✅ Output saved at: {output_path}")


# -----------------------------
# RUN
# -----------------------------
if __name__ == "__main__":
    process_markdown(INPUT_FILE, OUTPUT_FILE)
