import zipfile
import xml.etree.ElementTree as ET
import sys
import io

def extract_text_from_docx(path):
    try:
        document = zipfile.ZipFile(path)
        xml_content = document.read('word/document.xml')
        document.close()
        tree = ET.XML(xml_content)
        
        paragraphs = []
        for paragraph in tree.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
            texts = [node.text
                     for node in paragraph.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t')
                     if node.text]
            if texts:
                paragraphs.append(''.join(texts))
        return '\n'.join(paragraphs)
    except Exception as e:
        return f"Error reading {path}: {str(e)}"

if __name__ == '__main__':
    with io.open('extracted_texts.txt', 'w', encoding='utf-8') as f:
        for arg in sys.argv[1:]:
            f.write(f"=== Document: {arg} ===\n")
            f.write(extract_text_from_docx(arg))
            f.write("\n\n")
