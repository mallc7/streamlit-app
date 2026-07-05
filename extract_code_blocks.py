import os
import glob
import re

def parse_expts():
    txt_files = sorted(glob.glob("*.txt"))
    
    # Exclude extract_pdfs.py or other script logs
    txt_files = [f for f in txt_files if "Expt" in f]
    
    for txt_file in txt_files:
        print(f"========================================\nFILE: {txt_file}\n========================================")
        with open(txt_file, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Look for code section
        # Often starts with "Code:" and ends with "Output:" or "Conclusion:"
        code_match = re.search(r'(?:Code:|CODE:)(.*?)(?:Output:|OUTPUT:|Conclusion:|CONCLUSION:|$)', content, re.DOTALL | re.IGNORECASE)
        if code_match:
            code_text = code_match.group(1).strip()
            # Save it to a file
            out_name = txt_file.replace(".txt", "_code.txt")
            with open(out_name, "w", encoding="utf-8") as out_f:
                out_f.write(code_text)
            print(f"Extracted code section to {out_name} (Length: {len(code_text)} chars)")
        else:
            print(f"Could not find standard 'Code:' block in {txt_file}. Writing first 200 lines to debug.")
            # Let's write the first 200 lines to a debug file
            lines = content.splitlines()[:200]
            with open(txt_file.replace(".txt", "_debug.txt"), "w", encoding="utf-8") as out_f:
                out_f.write("\n".join(lines))

if __name__ == "__main__":
    parse_expts()
