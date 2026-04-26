from markdown_it import MarkdownIt

def chunk_markdown(md_text):
    md = MarkdownIt()
    tokens = md.parse(md_text)

    chunks = []
    current_heading = None
    in_paragraph = False
    paragraph_text = ""

    for token in tokens:
        # ✅ Handle headings
        if token.type == "heading_open":
            current_heading = None

        elif token.type == "inline" and token.map:
            # If previous token was heading_open → this is heading text
            prev = tokens[tokens.index(token) - 1]
            if prev.type == "heading_open":
                current_heading = token.content

        # ✅ Start paragraph
        elif token.type == "paragraph_open":
            in_paragraph = True
            paragraph_text = ""

        # ✅ Collect paragraph text
        elif token.type == "inline" and in_paragraph:
            paragraph_text += token.content + " "

        # ✅ End paragraph
        elif token.type == "paragraph_close":
            in_paragraph = False
            paragraph_text = paragraph_text.strip()

            if paragraph_text:
                chunks.append({
                    "heading": current_heading if current_heading else "No Heading",
                    "text": paragraph_text
                })

    return chunks


# 🔹 Input file
input_path = r"C:\Users\himan\Downloads\unstructured_notes.md"

# 🔹 Output file
output_path = r"C:\Users\himan\Documents\chunk_output.txt"


# Read file
with open(input_path, "r", encoding="utf-8") as f:
    md_text = f.read()

# Process
chunks = chunk_markdown(md_text)

# ⚠️ Debug check
if not chunks:
    print("❌ No chunks found. Check if file has proper paragraphs.")
else:
    print(f"✅ Found {len(chunks)} chunks")

# Write output
with open(output_path, "w", encoding="utf-8") as f:
    for i, chunk in enumerate(chunks):
        f.write(f"\nChunk {i+1}:\n")
        f.write(f"Heading: {chunk['heading']}\n")
        f.write(f"Text: {chunk['text']}\n")
        f.write("-" * 50 + "\n")

print(f"✅ Output saved at: {output_path}")
