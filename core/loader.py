def load_documents(path):
    """:returns dict of document ids and text"""
    documents = {}

    with open(path, 'r', encoding='utf8') as f:
        content = f.read()

    docs = content.split('.I ')[1:]
    for doc in docs:
        lines = doc.splitlines()
        doc_id = int(lines[0])
        text = ""
        collect = False

        for line in lines[1:]:
            if line.startswith('.W'):
                collect = True
                continue

            if line.startswith('.'):
                collect = False
            if collect:
                text += " " + line

        documents[doc_id] = text

    return documents


print(load_documents('data/CISI.ALL'))
