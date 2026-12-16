import streamlit as st

questions = [
    {
        "q": "Which technique is used to make millions of copies of a specific DNA segment?",
        "options": ["PCR", "Western blot", "Gel electrophoresis", "BLAST"],
        "answer": "PCR",
    },
    {
        "q": "Which enzymes act as molecular scissors, cutting DNA at specific sites?",
        "options": ["DNA ligase", "Restriction enzymes", "Taq polymerase", "Helicase"],
        "answer": "Restriction enzymes",
    },
    {
        "q": "Which tumour suppressor gene is called the guardian of the genome?",
        "options": ["TP53", "GAPDH", "MYC", "ACTB"],
        "answer": "TP53",
    },
    {
        "q": "Which technique separates DNA fragments by size using an electric field?",
        "options": ["PCR", "Western blot", "Gel electrophoresis", "Centrifugation"],
        "answer": "Gel electrophoresis",
    },
    {
        "q": "Which gene-editing tool uses the Cas9 protein?",
        "options": ["RNA interference", "CRISPR", "ELISA", "Gel electrophoresis"],
        "answer": "CRISPR",
    },
    {
        "q": "What is the small circular DNA molecule used to carry genes into bacteria called?",
        "options": ["Ribosome", "Chromosome", "Histone", "Plasmid"],
        "answer": "Plasmid",
    },
    {
        "q": "Which type of RNA carries amino acids to the ribosome?",
        "options": ["mRNA", "rRNA", "tRNA", "miRNA"],
        "answer": "tRNA",
    },
    {
        "q": "Which lab technique uses enzyme-linked antibodies to detect proteins in a sample?",
        "options": ["ELISA", "PCR", "BLAST", "Gel electrophoresis"],
        "answer": "ELISA",
    },
    {
        "q": "Which enzyme joins DNA fragments together?",
        "options": ["DNA helicase", "Taq polymerase", "DNA ligase", "Restriction enzymes"],
        "answer": "DNA ligase",
    },
    {
        "q": "Which heat-stable enzyme is used in PCR to build new DNA strands?",
        "options": ["DNA ligase", "Taq polymerase", "RNA polymerase", "Reverse transcriptase"],
        "answer": "Taq polymerase",
    },
    {
        "q": "What is the process of putting foreign DNA into bacterial cells called?",
        "options": ["Transcription", "Translation", "Transformation", "Replication"],
        "answer": "Transformation",
    },
    {
        "q": "Which technique detects specific proteins on a membrane using antibodies?",
        "options": ["Southern blot", "Western blot", "Northern blot", "PCR"],
        "answer": "Western blot",
    },
    {
        "q": "What does mRNA stand for?",
        "options": ["Messenger RNA", "Mitochondrial RNA", "Mutant RNA", "Modified RNA"],
        "answer": "Messenger RNA",
    },
    {
        "q": "What type of bond joins amino acids together in a protein?",
        "options": ["Hydrogen bond", "Glycosidic bond", "Peptide bond", "Phosphodiester bond"],
        "answer": "Peptide bond",
    },
    {
        "q": "Which type of cell can develop into many different cell types?",
        "options": ["Red blood cell", "Stem cell", "Neuron", "Epithelial cell"],
        "answer": "Stem cell",
    },
    {
        "q": "What is the process of making RNA from a DNA template called?",
        "options": ["Translation", "Replication", "Transformation", "Transcription"],
        "answer": "Transcription",
    },
    {
        "q": "Which tool compares a DNA sequence against huge databases to find matches?",
        "options": ["ELISA", "BLAST", "PCR", "Gel electrophoresis"],
        "answer": "BLAST",
    },
    {
        "q": "Which sugar is found in the backbone of DNA?",
        "options": ["Ribose", "Glucose", "Deoxyribose", "Fructose"],
        "answer": "Deoxyribose",
    },
    {
        "q": "Which base is found in RNA but not in DNA?",
        "options": ["Thymine", "Uracil", "Adenine", "Guanine"],
        "answer": "Uracil",
    },
    {
        "q": "What is the complete set of genetic material in an organism called?",
        "options": ["Proteome", "Transcriptome", "Plasmid", "Genome"],
        "answer": "Genome",
    },
]

st.title("Bioteins")

if "index" not in st.session_state:
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.checked = False
    st.session_state.correct = False

i = st.session_state.index

if i < len(questions):
    q = questions[i]
    st.subheader(f"Question {i + 1} of {len(questions)}")
    choice = st.radio(q["q"], q["options"], index=None, key=f"q{i}")

    if not st.session_state.checked:
        if st.button("Submit") and choice is not None:
            st.session_state.checked = True
            st.session_state.correct = (choice == q["answer"])
            if st.session_state.correct:
                st.session_state.score += 1
            st.rerun()
    else:
        if st.session_state.correct:
            st.success("Correct!")
        else:
            st.error("Not quite. The answer is " + q["answer"] + ".")
        if st.button("Next question"):
            st.session_state.index += 1
            st.session_state.checked = False
            st.rerun()
else:
    st.success("Quiz finished! Your score: " + str(st.session_state.score) + " out of " + str(len(questions)))
    if st.button("Restart"):
        st.session_state.clear()
        st.rerun()

