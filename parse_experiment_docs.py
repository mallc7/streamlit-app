import os
import re
import json

def clean_text_block(text, is_code=False):
    lines = text.splitlines()
    cleaned_lines = []
    
    # Header and footer patterns
    page_pat = re.compile(r'^---\s*PAGE\s*\d+\s*---$', re.IGNORECASE)
    header_pat1 = re.compile(r'GOA\s+COLLEGE\s+OF\s+ENGINEERING', re.IGNORECASE)
    header_pat2 = re.compile(r'Bhausaheb\s+Bandodkar', re.IGNORECASE)
    header_pat3 = re.compile(r'Experiment\s+No:', re.IGNORECASE)
    footer_pat = re.compile(r'Malcolm\s+Alfonso', re.IGNORECASE)
    
    for line in lines:
        stripped = line.strip()
        if not stripped:
            if is_code:
                cleaned_lines.append("")
            continue
            
        # Check if line is a header/footer
        if page_pat.search(stripped):
            continue
        if header_pat1.search(stripped) or header_pat2.search(stripped) or header_pat3.search(stripped):
            continue
        if footer_pat.search(stripped):
            continue
            
        cleaned_lines.append(line)
        
    if is_code:
        return "\n".join(cleaned_lines).strip()
    else:
        text_content = []
        for line in cleaned_lines:
            cleaned_line = re.sub(r'\s+', ' ', line).strip()
            if cleaned_line:
                text_content.append(cleaned_line)
        
        joined = " ".join(text_content)
        joined = re.sub(r'\s+', ' ', joined)
        return joined.strip()

def pre_clean_line(line):
    stripped = line.strip()
    if not stripped:
        return ""
        
    # Check for page markers
    if re.search(r'^---\s*PAGE\s*\d+\s*---$', stripped, re.IGNORECASE):
        return ""
        
    # Remove header
    header_pattern = re.compile(
        r'GOA\s+COLLEGE\s+OF\s+ENGINEERING\s+“Bhausaheb\s+Bandodkar\s+Technical\s+Education\s+Complex”'
        r'(?:\s+Experiment\s+No:\s*\d+)?(?:\s+Date:\s*\S+)?',
        re.IGNORECASE
    )
    line = header_pattern.sub('', line)
    
    # Remove footer
    footer_pattern = re.compile(
        r'Malcolm\s+Alfonso\s+24B-CO-032(?:\s+page:\s*\d+)?(?:\s+Page\s+no:\s*\d+)?',
        re.IGNORECASE
    )
    line = footer_pattern.sub('', line)
    
    # Remove page numbers
    line = re.sub(r'\bpage\s*(?:no)?\s*:\s*\d+\b', '', line, flags=re.IGNORECASE)
    
    return line

def parse_file(filepath):
    print(f"Parsing: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    aim_lines = []
    theory_lines = []
    code_nx_lines = []
    code_nonx_lines = []
    conclusion_lines = []
    
    state = "INIT"
    
    for line in lines:
        cleaned_line = pre_clean_line(line)
        stripped = cleaned_line.strip()
        
        # Detect state transitions on pre-cleaned line
        if re.search(r'^\s*Aim\s*:', stripped, re.IGNORECASE):
            state = "AIM"
            parts = stripped.split(":", 1)
            if len(parts) > 1 and parts[1].strip():
                aim_lines.append(parts[1].strip() + "\n")
            continue
            
        elif re.search(r'^\s*Theory\s*:', stripped, re.IGNORECASE):
            state = "THEORY"
            parts = stripped.split(":", 1)
            if len(parts) > 1 and parts[1].strip():
                theory_lines.append(parts[1].strip() + "\n")
            continue
            
        elif re.search(r'^\s*Code\s*:', stripped, re.IGNORECASE) or re.search(r'using\s+network\.?\s*x', stripped, re.IGNORECASE):
            state = "CODE_NX"
            continue
            
        elif re.search(r'without\s+network\.?\s*x', stripped, re.IGNORECASE):
            state = "CODE_NONX"
            continue
            
        elif re.search(r'^\s*Output\s*:', stripped, re.IGNORECASE):
            if state == "CODE_NX":
                state = "OUTPUT_NX"
            elif state == "CODE_NONX":
                state = "OUTPUT_NONX"
            continue
            
        elif re.search(r'^\s*Conclusion\s*:', stripped, re.IGNORECASE):
            state = "CONCLUSION"
            parts = stripped.split(":", 1)
            if len(parts) > 1 and parts[1].strip():
                conclusion_lines.append(parts[1].strip() + "\n")
            continue
            
        # Accumulate content based on state (use raw line but without header/footer prefix/suffix)
        # We use cleaned_line so that page headers/footers don't get appended to the code/text
        if state == "AIM":
            aim_lines.append(cleaned_line)
        elif state == "THEORY":
            theory_lines.append(cleaned_line)
        elif state == "CODE_NX":
            code_nx_lines.append(cleaned_line)
        elif state == "CODE_NONX":
            code_nonx_lines.append(cleaned_line)
        elif state == "CONCLUSION":
            conclusion_lines.append(cleaned_line)
            
    return {
        "aim": clean_text_block("".join(aim_lines)),
        "theory": clean_text_block("".join(theory_lines)),
        "code_with_nx": clean_text_block("".join(code_nx_lines), is_code=True),
        "code_without_nx": clean_text_block("".join(code_nonx_lines), is_code=True),
        "conclusion": clean_text_block("".join(conclusion_lines))
    }

def main():
    expt_files = {
        "Experiment 1": "Expt1_GTC.txt",
        "Experiment 2": "Expt2_GTC.txt",
        "Experiment 3": "Expt3_GTC.txt",
        "Experiment 4": "Expt4_GTC.txt",
        "Experiment 5": "Expt5_GTC.txt",
        "Experiment 6": "Expt6_GTC.txt",
        "Experiment 7": "_Expt7_GTC.txt",
        "Experiment 8": "Expt8_GTC.txt",
        "Experiment 9": "Expt9_GTC.txt",
        "Experiment 10": "Expt10_GTC.txt",
        "Experiment 11": "Expt11_GTC.txt",
    }
    
    parsed_results = {}
    for key, filename in expt_files.items():
        if os.path.exists(filename):
            parsed_results[key] = parse_file(filename)
        else:
            print(f"Warning: File {filename} not found!")
            
    out_path = "parsed_experiment_data.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(parsed_results, f, indent=4)
    print(f"Successfully wrote parsed results to {out_path}")

if __name__ == "__main__":
    main()
