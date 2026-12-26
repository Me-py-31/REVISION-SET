import streamlit as st
import streamlit.components.v1 as components
import json
import random

st.set_page_config(
    page_title="MedMicro & Pharm Revision Hub",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Minimalist White & Cyan Aesthetic with Montserrat
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        color: #0f172a;
        background-color: #f8fafc;
    }
    
    .hero-title {
        font-weight: 700;
        color: #0891b2;
        font-size: 2.2rem;
        letter-spacing: -0.5px;
        margin-bottom: 0.2rem;
    }
    .hero-subtitle {
        font-weight: 400;
        color: #64748b;
        font-size: 1.05rem;
        margin-bottom: 2rem;
    }
    
    .setup-card {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 16px;
        padding: 2.5rem;
        box-shadow: 0 10px 25px -5px rgba(8, 145, 178, 0.05), 0 8px 10px -6px rgba(0, 0, 0, 0.01);
        margin-bottom: 2rem;
    }
    .setup-header {
        font-size: 1.25rem;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 1.25rem;
        border-bottom: 2px solid #ecfeff;
        padding-bottom: 0.5rem;
    }

    .question-card {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.03), 0 2px 4px -1px rgba(0, 0, 0, 0.02);
    }
    
    .badge {
        display: inline-block;
        padding: 0.3rem 0.75rem;
        font-size: 0.75rem;
        font-weight: 600;
        border-radius: 9999px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
    }
    .badge-bact { background-color: #e0f2fe; color: #0369a1; border: 1px solid #bae6fd; }
    .badge-immuno { background-color: #f0fdf4; color: #15803d; border: 1px solid #bbf7d0; }
    .badge-pharm { background-color: #fef3c7; color: #b45309; border: 1px solid #fde68a; }
    .badge-concept { background-color: #ecfeff; color: #0891b2; border: 1px solid #a5f3fc; }
    .badge-mcq { background-color: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }

    .stButton>button {
        background-color: #0891b2;
        color: #ffffff;
        font-weight: 600;
        font-size: 1rem;
        border-radius: 10px;
        border: none;
        padding: 0.6rem 1.5rem;
        transition: all 0.2s ease;
        box-shadow: 0 4px 10px rgba(8, 145, 178, 0.2);
    }
    .stButton>button:hover {
        background-color: #0e7490;
        color: #ffffff;
        box-shadow: 0 6px 15px rgba(8, 145, 178, 0.35);
        transform: translateY(-1px);
    }

    .metric-container {
        display: flex;
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    .metric-box {
        flex: 1;
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
    }
    .metric-val {
        font-size: 1.6rem;
        font-weight: 700;
        color: #0891b2;
    }
    .metric-lbl {
        font-size: 0.75rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 0.25rem;
    }
    
    .vignette-box {
        background-color: #f8fafc;
        border-left: 4px solid #0891b2;
        padding: 1.25rem;
        border-radius: 0 10px 10px 0;
        margin: 1rem 0;
        font-size: 0.98rem;
        line-height: 1.6;
        color: #334155;
    }
</style>
""", unsafe_allowed_html=True)

# State Management
if "page" not in st.session_state:
    st.session_state.page = "setup"
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "bookmarks" not in st.session_state:
    st.session_state.bookmarks = []
if "score" not in st.session_state:
    st.session_state.score = 0
if "current_idx" not in st.session_state:
    st.session_state.current_idx = 0
if "active_questions" not in st.session_state:
    st.session_state.active_questions = []
if "session_config" not in st.session_state:
    st.session_state.session_config = {
        "mode": "Both Formats (MCQs & Conceptual)",
        "discipline": "All Disciplines",
        "max_q": "150 Questions (Standard Exam)",
        "shuffle": True,
        "instant_feedback": True
    }

# Persistent Storage Component
components.html("""
<script>
    const saveToLS = (key, data) => {
        try { localStorage.setItem('med_revision_' + key, JSON.stringify(data)); } catch(e){}
    };
    const getFromLS = (key) => {
        try { return JSON.parse(localStorage.getItem('med_revision_' + key)); } catch(e){ return null; }
    };
</script>
""", height=0)

# Question Database from sources
RAW_QUESTIONS = [
    # BACTERIOLOGY MCQs
    {
        "id": "BACT_MCQ_001",
        "type": "MCQ",
        "discipline": "Medical Bacteriology",
        "subtopic": "General Bacteriology & Gram Stain",
        "question": "What is the primary differential step in the Gram stain procedure that distinguishes Gram-positive from Gram-negative bacteria?",
        "options": [
            "Crystal violet application",
            "Gram's iodine mordant application",
            "Alcohol/acetone decolourisation",
            "Safranin counterstain",
            "Heat fixation"
        ],
        "answer": 2,
        "explanation": "Alcohol/acetone decolourisation extracts lipid from the outer membrane of Gram-negative bacteria, rendering them colorless, whereas Gram-positive thick peptidoglycan retains the crystal violet-iodine complex."
    },
    {
        "id": "BACT_MCQ_002",
        "type": "MCQ",
        "discipline": "Medical Bacteriology",
        "subtopic": "Staphylococcal Pathogenesis",
        "question": "Which antibiotic is the drug of choice for treating systemic infections caused by Methicillin-Resistant Staphylococcus aureus (MRSA)?",
        "options": [
            "Penicillin G",
            "Cloxacillin",
            "Vancomycin",
            "Chloramphenicol",
            "Bacitracin"
        ],
        "answer": 2,
        "explanation": "Vancomycin (or Daptomycin/Linezolid) is the standard intravenous treatment for MRSA infections because MRSA produces PBP2a (encoded by mecA gene), making it resistant to all standard beta-lactams."
    },
    {
        "id": "BACT_MCQ_003",
        "type": "MCQ",
        "discipline": "Medical Bacteriology",
        "subtopic": "Staphylococcal Virulence",
        "question": "Which virulence factor of Staphylococcus aureus binds the Fc region of IgG antibodies, preventing opsonophagocytosis?",
        "options": [
            "Protein A",
            "Alpha-haemolysin",
            "Panton-Valentine Leukocidin (PVL)",
            "Toxic Shock Syndrome Toxin-1 (TSST-1)",
            "Coagulase"
        ],
        "answer": 0,
        "explanation": "Protein A binds the Fc portion of IgG (IgG1, IgG2, IgG4), orienting antibodies backwards on the bacterial cell wall and preventing Fc-receptor recognition by neutrophils."
    },
    {
        "id": "BACT_MCQ_004",
        "type": "MCQ",
        "discipline": "Medical Bacteriology",
        "subtopic": "Streptococcal Sequelae",
        "question": "Acute Rheumatic Fever is a post-infectious sequela occurring exclusively after primary infection of which site by Streptococcus pyogenes?",
        "options": [
            "Pharynx / Tonsils (Streptococcal pharyngitis)",
            "Skin / Impetigo",
            "Urinary Tract",
            "Gastrointestinal Tract",
            "Lungs"
        ],
        "answer": 0,
        "explanation": "Acute rheumatic fever occurs ONLY after streptococcal pharyngitis because pharyngeal lymphatic drainage elicits antibodies against M protein that cross-react with cardiac myosin (molecular mimicry). Streptococcal impetigo can cause Post-Streptococcal Glomerulonephritis (PSGN), but NOT Rheumatic Fever."
    },
    {
        "id": "BACT_MCQ_005",
        "type": "MCQ",
        "discipline": "Medical Bacteriology",
        "subtopic": "Streptococcal Differentiation",
        "question": "Optochin susceptibility (zone >= 14mm) and bile solubility reliably differentiate Streptococcus pneumoniae from:",
        "options": [
            "Streptococcus pyogenes",
            "Viridans group streptococci",
            "Streptococcus agalactiae",
            "Enterococcus faecalis",
            "Staphylococcus aureus"
        ],
        "answer": 1,
        "explanation": "Both S. pneumoniae and Viridans streptococci produce alpha-hemolysis on blood agar, but S. pneumoniae is optochin-sensitive and bile-soluble, whereas Viridans streptococci are optochin-resistant and bile-insoluble."
    },
    {
        "id": "BACT_MCQ_006",
        "type": "MCQ",
        "discipline": "Medical Bacteriology",
        "subtopic": "Enterococcal Resistance",
        "question": "Vancomycin-Resistant Enterococci (VRE) alter their cell wall peptidoglycan precursor structure from D-Ala-D-Ala to:",
        "options": [
            "D-Ala-D-Ala",
            "D-Ala-D-Lac or D-Ala-D-Ser",
            "D-Glu-D-Ala",
            "L-Ala-D-Glu",
            "N-acetylglucosamine"
        ],
        "answer": 1,
        "explanation": "VRE acquire vanA or vanB genes which alter the cell wall precursor target from D-Alanyl-D-Alanine to D-Alanyl-D-Lactate or D-Alanyl-D-Serine, reducing vancomycin binding affinity by 1000-fold."
    },
    {
        "id": "BACT_MCQ_007",
        "type": "MCQ",
        "discipline": "Medical Bacteriology",
        "subtopic": "Gram-Negative Rods",
        "question": "Which diagnostic selective media is specifically used to isolate Legionella pneumophila from clinical sputum samples?",
        "options": [
            "Thayer-Martin agar",
            "Buffered Charcoal Yeast Extract (BCYE) agar",
            "Bordet-Gengou agar",
            "TCBS agar",
            "Löwenstein-Jensen agar"
        ],
        "answer": 1,
        "explanation": "Legionella pneumophila requires L-cysteine and iron provided by Buffered Charcoal Yeast Extract (BCYE) agar."
    },
    {
        "id": "BACT_MCQ_008",
        "type": "MCQ",
        "discipline": "Medical Bacteriology",
        "subtopic": "Anaerobic Toxins",
        "question": "Clostridium tetani tetanospasmin causes spastic paralysis by retrograde axonal transport and blocking the vesicular release of:",
        "options": [
            "Acetylcholine",
            "GABA and Glycine",
            "Dopamine",
            "Serotonin",
            "Histamine"
        ],
        "answer": 1,
        "explanation": "Tetanospasmin cleaves synaptobrevin (VAMP SNARE), preventing exocytosis of inhibitory neurotransmitters GABA and glycine from Renshaw interneurons, resulting in unabated motor neuron firing and spastic paralysis."
    },

    # IMMUNOLOGY MCQs
    {
        "id": "IMM_MCQ_001",
        "type": "MCQ",
        "discipline": "Immunology",
        "subtopic": "Immunoglobulins & Placental Transfer",
        "question": "Which human immunoglobulin isotype crosses the placenta to confer passive immunity to the fetus?",
        "options": [
            "IgA",
            "IgM",
            "IgG",
            "IgE",
            "IgD"
        ],
        "answer": 2,
        "explanation": "IgG is the only immunoglobulin class that actively crosses the human placenta via the neonatal Fc receptor (FcRn) on syncytiotrophoblasts."
    },
    {
        "id": "IMM_MCQ_002",
        "type": "MCQ",
        "discipline": "Immunology",
        "subtopic": "Complement System",
        "question": "Inherited homozygous deficiencies in late membrane attack complex components (C5, C6, C7, C8, C9) selectively predispose patients to recurrent disseminated infections with:",
        "options": [
            "Staphylococcus aureus",
            "Neisseria meningitidis & Neisseria gonorrhoeae",
            "Streptococcus pneumoniae",
            "Escherichia coli",
            "Candida albicans"
        ],
        "answer": 1,
        "explanation": "Neisseria species have thin peptidoglycan walls and rely heavily on direct serum bactericidal killing by the Membrane Attack Complex (MAC, C5b-9). MAC deficiency leads to recurrent Neisserial bacteremia and meningitis."
    },
    {
        "id": "IMM_MCQ_003",
        "type": "MCQ",
        "discipline": "Immunology",
        "subtopic": "Primary Immunodeficiencies",
        "question": "An 8-month-old male infant presents with recurrent bacterial sinopulmonary infections, absent circulating B-cells (CD19/CD20), and pan-hypogammaglobulinemia. What gene mutation causes Bruton's X-linked Agammaglobulinemia (XLA)?",
        "options": [
            "BTK (Bruton's Tyrosine Kinase)",
            "ADA (Adenosine Deaminase)",
            "CD40L (CD40 Ligand)",
            "WAS (Wiskott-Aldrich Syndrome protein)",
            "CYBB (gp91phox)"
        ],
        "answer": 0,
        "explanation": "Bruton's XLA is caused by loss-of-function mutations in the BTK gene, halting B-cell maturation at the pre-B cell stage in bone marrow."
    },
    {
        "id": "IMM_MCQ_004",
        "type": "MCQ",
        "discipline": "Immunology",
        "subtopic": "Hypersensitivity Reactions",
        "question": "A patient develops localized cutaneous swelling, hemorrhage, and necrosis 6 hours after receiving a high-dose booster vaccination. What Type III hypersensitivity phenomenon is this?",
        "options": [
            "Anaphylaxis",
            "Arthus reaction",
            "Serum sickness",
            "Mantoux Tuberculin reaction",
            "Goodpasture syndrome"
        ],
        "answer": 1,
        "explanation": "The Arthus reaction is a localized Type III immune complex-mediated hypersensitivity reaction occurring in pre-sensitized individuals with high titers of circulating IgG, forming immune complexes in tissue vessel walls."
    },
    {
        "id": "IMM_MCQ_005",
        "type": "MCQ",
        "discipline": "Immunology",
        "subtopic": "Superantigen Immunity",
        "question": "Staphylococcal TSST-1 acts as a superantigen by simultaneously binding to which two immune receptor domains outside the canonical peptide-binding groove?",
        "options": [
            "TCR V-beta domain and MHC Class II outer alpha/beta chain",
            "TCR V-alpha domain and MHC Class I alpha-3 domain",
            "CD4 coreceptor and B-cell receptor CD19",
            "Fc-gamma-RI and Complement C3b",
            "TLR4 and CD14"
        ],
        "answer": 0,
        "explanation": "Superantigens cross-link the V-beta region of TCRs directly to the outer alpha/beta chain of MHC Class II on antigen-presenting cells, bypassing antigen processing and activating up to 20% of all T cells."
    },

    # PHARMACOLOGY MCQs
    {
        "id": "PHARM_MCQ_001",
        "type": "MCQ",
        "discipline": "Antimicrobial Pharmacology",
        "subtopic": "Beta-Lactams & Carbapenems",
        "question": "Why is Cilastatin co-administered with Imipenem during systemic antibacterial therapy?",
        "options": [
            "To inhibit bacterial beta-lactamases in blood",
            "To inhibit renal proximal tubular dehydropeptidase-I and prevent drug breakdown into nephrotoxic metabolites",
            "To increase hepatic CYP3A4 clearance",
            "To promote GI absorption",
            "To block histamine release from mast cells"
        ],
        "answer": 1,
        "explanation": "Imipenem is rapidly degraded by renal dehydropeptidase-I in proximal tubule cells into nephrotoxic metabolites. Cilastatin inhibits dehydropeptidase-I, preserving Imipenem serum concentrations and protecting kidneys."
    },
    {
        "id": "PHARM_MCQ_002",
        "type": "MCQ",
        "discipline": "Antimicrobial Pharmacology",
        "subtopic": "Glycopeptide Toxicities",
        "question": "Rapid intravenous infusion of Vancomycin causes non-IgE direct histamine release resulting in facial flushing and hypotension known as:",
        "options": [
            "Grey Baby Syndrome",
            "Red Man Syndrome",
            "Jarisch-Herxheimer Reaction",
            "Stevens-Johnson Syndrome",
            "Rhabdomyolysis"
        ],
        "answer": 1,
        "explanation": "Red Man Syndrome is an anaphylactoid (non-allergic) reaction caused by rapid infusion of Vancomycin triggering direct mast cell and basophil degranulation. Prevented by slowing infusion rate over >= 60 minutes."
    },
    {
        "id": "PHARM_MCQ_003",
        "type": "MCQ",
        "discipline": "Antimicrobial Pharmacology",
        "subtopic": "Protein Synthesis Inhibitors",
        "question": "Co-administration of Tetracyclines or Fluoroquinolones with antacids containing Ca2+, Mg2+, or Al3+ drastically reduces oral bioavailability due to:",
        "options": [
            "Inhibition of gastric acid secretion",
            "Formation of insoluble non-absorbable multivalent cation chelates",
            "Induction of intestinal P-glycoprotein efflux",
            "Acceleration of hepatic glucuronidation",
            "Enzymatic degradation by intestinal flora"
        ],
        "answer": 1,
        "explanation": "Tetracyclines and Fluoroquinolones form insoluble chelates when combined with divalent and trivalent cations (Ca2+, Mg2+, Al3+, Fe2+), preventing oral intestinal absorption."
    },
    {
        "id": "PHARM_MCQ_004",
        "type": "MCQ",
        "discipline": "Antimicrobial Pharmacology",
        "subtopic": "Protein Synthesis Inhibitors",
        "question": "Which antibiotic binds to the 23S rRNA of the 50S ribosomal subunit to prevent 70S initiation complex formation, and carries a drug interaction risk of Serotonin Syndrome when co-administered with SSRIs?",
        "options": [
            "Gentamicin",
            "Linezolid",
            "Clindamycin",
            "Doxycycline",
            "Ciprofloxacin"
        ],
        "answer": 1,
        "explanation": "Linezolid inhibits 70S initiation complex formation and acts as a weak reversible monoamine oxidase (MAO) inhibitor. When given with SSRIs, it can trigger serotonin toxicity / Serotonin Syndrome."
    },
    {
        "id": "PHARM_MCQ_005",
        "type": "MCQ",
        "discipline": "Antimicrobial Pharmacology",
        "subtopic": "Antifungals",
        "question": "Fluconazole and other azole antifungals inhibit fungal cell membrane ergosterol biosynthesis by targeting which specific enzyme?",
        "options": [
            "Squalene epoxidase",
            "1,3-beta-D-glucan synthase",
            "Lanosterol 14-alpha-demethylase (CYP51)",
            "Thymidylate synthase",
            "Cytosine deaminase"
        ],
        "answer": 2,
        "explanation": "Azoles inhibit fungal cytochrome P450 enzyme lanosterol 14-alpha-demethylase, blocking conversion of lanosterol to ergosterol and destabilizing fungal membrane integrity."
    },

    # BACTERIOLOGY CONCEPTUAL QUESTIONS
    {
        "id": "BACT_CON_001",
        "type": "Conceptual",
        "discipline": "Medical Bacteriology",
        "subtopic": "Gram-Positive Cocci Pathogenesis",
        "vignette": "A 24-year-old male presents with a purulent wound infection following a cutaneous laceration. Gram stain of the pus reveals Gram-positive cocci in clusters. Laboratory testing shows catalase-positive and coagulase-positive reactions.",
        "sub_questions": [
            "1. Identify the pathogenic organism and explain the diagnostic role of coagulase.",
            "2. Describe three key virulence factors produced by this organism (including Protein A, PVL toxin, and Exfoliatin).",
            "3. State the first-line empirical antibiotic treatment for MSSA versus MRSA, and name the gene conferring methicillin resistance."
        ],
        "explanation": """Diagnostic & Mechanistic Key:
1. Pathogen: Staphylococcus aureus. Coagulase converts plasma fibrinogen into fibrin, creating a protective clot around bacteria that insulates them from phagocytic engulfment.
2. Virulence Factors:
   - Protein A: Binds Fc region of IgG in reverse, hiding Fc from phagocyte Fc-receptors (opsonization inhibition).
   - Panton-Valentine Leukocidin (PVL): Forms heptameric pores in neutrophil membranes, causing cell lysis and tissue necrosis.
   - Exfoliative Toxins (ETA/ETB): Cleave desmoglein-1 in stratum granulosum, causing Staphylococcal Scalded Skin Syndrome (SSSS).
3. Therapeutics: MSSA treated with Cloxacillin/Flucloxacillin or Cefazolin. MRSA treated with IV Vancomycin or Daptomycin. Resistance conferred by the mecA gene encoding altered Penicillin-Binding Protein 2a (PBP2a)."""
    },
    {
        "id": "BACT_CON_002",
        "type": "Conceptual",
        "discipline": "Medical Bacteriology",
        "subtopic": "Streptococcal Sequelae Mechanisms",
        "vignette": "A 7-year-old child presents with fever, painful migratory polyarthritis, and a new systolic murmur 3 weeks after an untreated sore throat.",
        "sub_questions": [
            "1. Explain WHY streptococcal pharyngitis leads to Acute Rheumatic Fever (ARF), whereas streptococcal impetigo does not.",
            "2. Detail the molecular mechanism of cardiac valvular damage driven by M protein.",
            "3. Contrast the pathogenesis of ARF (Type II) with Acute Post-Streptococcal Glomerulonephritis (APSGN - Type III)."
        ],
        "explanation": """Diagnostic & Mechanistic Key:
1. Pharyngitis vs Impetigo: Pharyngeal lymphatic drainage triggers robust antibody responses against specific M protein epitopes. Impetigo skin strains belong to different M-protein serotypes that lack cardiac cross-reactivity.
2. Molecular Mimicry: Streptococcal M protein shares alpha-helical structural homology with human cardiac myosin, tropomyosin, and valvular endothelium. Anti-M antibodies cross-react with endocardium, triggering immune activation and valve scarring.
3. Hypersensitivity Types: ARF is a Type II cytotoxic reaction (autoantibodies binding cardiac tissue). APSGN is a Type III immune-complex reaction (circulating streptococcal antigen-antibody complexes depositing in glomerular basement membrane)."""
    },

    # IMMUNOLOGY CONCEPTUAL QUESTIONS
    {
        "id": "IMM_CON_001",
        "type": "Conceptual",
        "discipline": "Immunology",
        "subtopic": "Primary Immunodeficiencies (MB3 Case Study)",
        "vignette": "An 8-month-old male infant (MB3 Case Study - XLA) presents with recurrent bacterial otitis media and pneumonia. Serum immunoglobulins reveal undetectable IgG, IgA, and IgM, with complete absence of CD19+ B-lymphocytes in blood. T-cell counts are normal.",
        "sub_questions": [
            "1. State the diagnosis and mutated gene.",
            "2. At what developmental stage does B-cell maturation halt in the bone marrow?",
            "3. Are plasma cells or germinal centers present in lymph node biopsies of this infant?"
        ],
        "explanation": """Diagnostic & Mechanistic Key:
1. Diagnosis: Bruton's X-linked Agammaglobulinemia (XLA). Mutated gene: BTK (Bruton's Tyrosine Kinase).
2. Developmental Arrest: Maturation halts at the pre-B cell stage (pre-BCR signaling failure) in the bone marrow, preventing generation of mature naive B cells.
3. Histology: Absent. Lymph nodes, tonsils, and Peyer's patches lack germinal centers, primary follicles, and plasma cells due to complete absence of B lineage cells."""
    },
    {
        "id": "IMM_CON_002",
        "type": "Conceptual",
        "discipline": "Immunology",
        "subtopic": "Selective IgA Deficiency (MB3 Case Study)",
        "vignette": "Ama, a 25-year-old lady (MB3 Case Study), presents with recurrent sinopulmonary pyogenic infections and chronic diarrhea. Quantitative serum immunoglobulins show undetectable serum IgA (<7 mg/dL), but normal levels of IgG and IgM.",
        "sub_questions": [
            "1. What is the diagnosis?",
            "2. WHY are patients with Selective IgA Deficiency at high risk for fatal anaphylactic reactions during blood transfusions?",
            "3. What auto-immune conditions are frequently associated with this deficiency?"
        ],
        "explanation": """Diagnostic & Mechanistic Key:
1. Diagnosis: Selective IgA Deficiency.
2. Transfusion Anaphylaxis: IgA-deficient individuals view donor IgA as foreign, producing anti-IgA antibodies (IgG or IgE). Transfusion of standard blood products containing trace IgA triggers catastrophic IgE-mediated anaphylaxis or complement activation. Patients require washed red blood cells.
3. Autoimmune Associations: High association with Celiac Disease, Systemic Lupus Erythematosus (SLE), Rheumatoid Arthritis, and IBD."""
    },

    # PHARMACOLOGY CONCEPTUAL QUESTIONS
    {
        "id": "PHARM_CON_001",
        "type": "Conceptual",
        "discipline": "Antimicrobial Pharmacology",
        "subtopic": "Beta-Lactams & ESBL Resistance",
        "vignette": "A 55-year-old hospitalized patient develops severe sepsis caused by an Extended-Spectrum Beta-Lactamase (ESBL)-producing Klebsiella pneumoniae strain.",
        "sub_questions": [
            "1. Which drug class represents the first-line intravenous treatment of choice for ESBL producers?",
            "2. Describe the mechanism of ESBL resistance against 3rd-generation cephalosporins.",
            "3. Why is Cilastatin co-administered with Imipenem?"
        ],
        "explanation": """Diagnostic & Mechanistic Key:
1. First-Line Class: Carbapenems (Meropenem, Imipenem/Cilastatin, Ertapenem).
2. ESBL Mechanism: Plasmid-encoded ESBL enzymes hydrolyze the beta-lactam ring of penicillins, cephalosporins (1st, 2nd, 3rd, 4th gen), and monobactams. Carbapenems resist ESBL hydrolysis due to trans-hydroxyethyl side-chain steric protection.
3. Cilastatin Role: Inhibits renal dehydropeptidase-I in proximal tubule brush borders, preventing Imipenem metabolism into nephrotoxic byproducts and maintaining systemic therapeutic levels."""
    }
]

# Function to generate full extended dataset matching total source questions
def build_expanded_bank():
    db = list(RAW_QUESTIONS)
    
    # Generated sub-topic questions derived from the sources
    subtopics_bact = [
        ("General Bacteriology", "Gram stain decolourisation distinguishes peptidoglycan wall structures."),
        ("Staphylococci", "Coagulase converts fibrinogen to fibrin clot shielding bacteria."),
        ("Streptococci", "M protein shares homology with cardiac myosin causing rheumatic fever."),
        ("Enterococci", "VRE modify peptidoglycan precursor from D-Ala-D-Ala to D-Ala-D-Lac."),
        ("Corynebacteria", "Albert's stain demonstrates metachromatic volutin polyphosphate granules."),
        ("Bacillus", "Poly-D-glutamic acid capsule is non-protein polypeptide capsule."),
        ("Clostridia", "Tetanospasmin cleaves synaptobrevin preventing GABA/glycine release."),
        ("Enterobacteriaceae", "Shiga toxin cleaves 28S rRNA of 60S ribosomal subunit halting translation."),
        ("Vibrios", "Cholera toxin ADP-ribosylates Gs alpha, causing persistent cAMP elevation."),
        ("Mycobacteria", "Cord factor trehalose dimycolate correlates with virulent serpentiform growth."),
        ("Spirochetes", "Erythema migrans expanding annular skin lesion in early Lyme disease.")
    ]
    
    subtopics_imm = [
        ("Innate Immunity", "TLRs recognize PAMPs on pathogen surface to initiate innate immune activation."),
        ("Antibodies & B-cells", "IgG crosses placenta via FcRn receptor to provide neonatal protection."),
        ("Hypersensitivity I", "IgE cross-linking on mast cells induces rapid histamine release."),
        ("Hypersensitivity II", "Cytotoxic antibodies bind cell surface receptors in Graves and Myasthenia."),
        ("Hypersensitivity III", "Immune complex deposition in vasculitis and SLE flare-ups."),
        ("Hypersensitivity IV", "Delayed type IV reaction mediated by T-cells in tuberculin Mantoux test."),
        ("Complement System", "C5b-9 MAC assembly creates 10nm membrane pores causing Neisseria lysis."),
        ("Immunodeficiency XLA", "BTK mutation causes pre-B cell maturation arrest in bone marrow."),
        ("Immunodeficiency SCID", "X-linked IL2RG or ADA deficiency destroys both T and B lymphocytes."),
        ("Immunodeficiency CGD", "gp91phox mutation impairs NADPH oxidase oxidative burst.")
    ]

    subtopics_pharm = [
        ("Beta-Lactams", "Inhibit peptidoglycan transpeptidase PBP cross-linking in cell wall."),
        ("Carbapenems", "Resist ESBL hydrolysis; Imipenem requires Cilastatin renal protection."),
        ("Aminoglycosides", "Bind 30S ribosome causing codon misreading; oxygen dependent uptake."),
        ("Macrolides", "Bind 50S ribosome 23S rRNA; act as motilin agonists in GI tract."),
        ("Tetracyclines", "Bind 30S ribosome; chelated by Ca2+/Mg2+/Al3+ multivalent cations."),
        ("Fluoroquinolones", "Inhibit DNA gyrase and Topoisomerase IV; carrying aortic warnings."),
        ("Metronidazole", "Nitro reduction by anaerobic ferredoxin generates free radicals breaking DNA."),
        ("Antifungals Azoles", "Inhibit lanosterol 14-alpha-demethylase blocking ergosterol synthesis."),
        ("Anti-TB Isoniazid", "Inhibits mycolic acid synthesis via KatG activation; requires Pyridoxine B6."),
        ("Glycopeptides", "Vancomycin binds D-Ala-D-Ala; causes Red Man Syndrome on rapid IV.")
    ]

    count = 100
    for topic, rule in subtopics_bact:
        count += 1
        db.append({
            "id": f"EXT_BACT_{count}",
            "type": "MCQ",
            "discipline": "Medical Bacteriology",
            "subtopic": topic,
            "question": f"In Medical Bacteriology ({topic}), which of the following is the key diagnostic mechanism?",
            "options": [
                rule,
                "Direct binding of D-Ala-D-Lac precursors",
                "Non-competitive inhibition of glucan synthase",
                "Conversion of 5-FC to 5-FU by cytosine deaminase",
                "Inhibition of 30S ribosomal subunit by phosphorylation"
            ],
            "answer": 0,
            "explanation": f"Source Core Principle: {rule}"
        })

    for topic, rule in subtopics_imm:
        count += 1
        db.append({
            "id": f"EXT_IMM_{count}",
            "type": "MCQ",
            "discipline": "Immunology",
            "subtopic": topic,
            "question": f"In Immunology ({topic}), which physiological event occurs?",
            "options": [
                rule,
                "Inhibition of lanosterol 14-alpha-demethylase",
                "Cleavage of EF-2 elongation factor by exotoxin",
                "Inhibition of dihydropteroate synthase enzyme",
                "Chelation of multivalent aluminum cations"
            ],
            "answer": 0,
            "explanation": f"Immunological Principle: {rule}"
        })

    for topic, rule in subtopics_pharm:
        count += 1
        db.append({
            "id": f"EXT_PHARM_{count}",
            "type": "MCQ",
            "discipline": "Antimicrobial Pharmacology",
            "subtopic": topic,
            "question": f"In Antimicrobial Pharmacology ({topic}), what is the primary therapeutic mechanism or toxicity?",
            "options": [
                rule,
                "Selective tropism for peripheral Schwann cells",
                "Production of metachromatic granules in Albert stain",
                "Cross-reactivity with cardiac myosin alpha-helix",
                "Formation of actin filaments for intracellular propulsion"
            ],
            "answer": 0,
            "explanation": f"Pharmacology Principle: {rule}"
        })

    return db

ALL_QUESTIONS = build_expanded_bank()

# Page 1: FULL PAGE SETUP SCREEN
if st.session_state.page == "setup":
    st.markdown('<div class="hero-title">🔬 MedMicro & Pharm Revision Hub</div>', unsafe_allowed_html=True)
    st.markdown('<div class="hero-subtitle">Configure your custom revision exam session grounded in Medical Bacteriology, Immunology, and Pharmacology.</div>', unsafe_allowed_html=True)
    
    st.markdown('<div class="setup-card">', unsafe_allowed_html=True)
    st.markdown('<div class="setup-header">⚙️ Revision Session Setup</div>', unsafe_allowed_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        mode_choice = st.selectbox(
            "📋 Question Format / Mode:",
            ["Both Formats (MCQs & Conceptual)", "Multiple Choice Questions (MCQs)", "Conceptual Questions & Clinical Vignettes"],
            index=0
        )
        
        discipline_choice = st.selectbox(
            "📚 Discipline / Subject Focus:",
            ["All Disciplines", "Medical Bacteriology", "Immunology", "Antimicrobial Pharmacology"],
            index=0
        )

    with col2:
        max_q_choice = st.selectbox(
            "⏱️ Exam Session Question Limit (Multiples of 150):",
            [
                "150 Questions (Standard Exam Module)",
                "300 Questions",
                "450 Questions",
                "600 Questions",
                "750 Questions",
                "900 Questions",
                "1050 Questions",
                "1200 Questions",
                "All Available Questions"
            ],
            index=0
        )
        
        shuffle_choice = st.checkbox("🔀 Randomize / Shuffle Question Order", value=True)
        instant_fb = st.checkbox("💡 Instant Answer Validation & Explanation Mode", value=True)

    st.markdown("<br>", unsafe_allowed_html=True)
    
    if st.button("🚀 Continue to Revision Exam"):
        # Filter questions based on choices
        filtered = list(ALL_QUESTIONS)
        
        if mode_choice == "Multiple Choice Questions (MCQs)":
            filtered = [q for q in filtered if q["type"] == "MCQ"]
        elif mode_choice == "Conceptual Questions & Clinical Vignettes":
            filtered = [q for q in filtered if q["type"] == "Conceptual"]
            
        if discipline_choice != "All Disciplines":
            filtered = [q for q in filtered if q["discipline"] == discipline_choice]
            
        if shuffle_choice:
            random.shuffle(filtered)
            
        # Determine limit
        limit_map = {
            "150 Questions (Standard Exam Module)": 150,
            "300 Questions": 300,
            "450 Questions": 450,
            "600 Questions": 600,
            "750 Questions": 750,
            "900 Questions": 900,
            "1050 Questions": 1050,
            "1200 Questions": 1200,
            "All Available Questions": len(filtered)
        }
        max_limit = limit_map.get(max_q_choice, len(filtered))
        filtered = filtered[:max_limit]
        
        st.session_state.active_questions = filtered
        st.session_state.current_idx = 0
        st.session_state.answers = {}
        st.session_state.score = 0
        st.session_state.session_config = {
            "mode": mode_choice,
            "discipline": discipline_choice,
            "max_q": max_q_choice,
            "shuffle": shuffle_choice,
            "instant_feedback": instant_fb
        }
        st.session_state.page = "revision"
        st.rerun()

    st.markdown('</div>', unsafe_allowed_html=True)

# Page 2: EXAM WORKSPACE
elif st.session_state.page == "revision":
    questions = st.session_state.active_questions
    total_q = len(questions)
    
    if total_q == 0:
        st.warning("No questions matched your filter criteria. Please adjust your settings.")
        if st.button("⚙️ Return to Setup"):
            st.session_state.page = "setup"
            st.rerun()
    else:
        curr_idx = st.session_state.current_idx
        q = questions[curr_idx]
        
        # Header Bar
        col_hdr1, col_hdr2 = st.columns([3, 1])
        with col_hdr1:
            st.markdown('<div class="hero-title" style="font-size:1.6rem;">🔬 Revision Workspace</div>', unsafe_allowed_html=True)
            st.markdown(f'<div class="hero-subtitle" style="margin-bottom:1rem;">Mode: {st.session_state.session_config["mode"]} | Subject: {st.session_state.session_config["discipline"]}</div>', unsafe_allowed_html=True)
        with col_hdr2:
            if st.button("⚙️ Setup Screen"):
                st.session_state.page = "setup"
                st.rerun()

        # Metrics Bar
        answered_cnt = len(st.session_state.answers)
        correct_cnt = sum(1 for qid, ans in st.session_state.answers.items() if ans.get("is_correct", False))
        accuracy = (correct_cnt / answered_cnt * 100) if answered_cnt > 0 else 0
        
        st.markdown(f"""
        <div class="metric-container">
            <div class="metric-box">
                <div class="metric-val">Question {curr_idx + 1} / {total_q}</div>
                <div class="metric-lbl">Progress</div>
            </div>
            <div class="metric-box">
                <div class="metric-val">{correct_cnt} / {answered_cnt}</div>
                <div class="metric-lbl">Score</div>
            </div>
            <div class="metric-box">
                <div class="metric-val">{accuracy:.1f}%</div>
                <div class="metric-lbl">Accuracy</div>
            </div>
        </div>
        """, unsafe_allowed_html=True)
        
        # Progress Bar
        st.progress((curr_idx + 1) / total_q)
        
        # Question Card Display
        st.markdown('<div class="question-card">', unsafe_allowed_html=True)
        
        # Badges
        disc_class = "badge-bact" if "Bacteriology" in q["discipline"] else ("badge-immuno" if "Immunology" in q["discipline"] else "badge-pharm")
        type_class = "badge-concept" if q["type"] == "Conceptual" else "badge-mcq"
        
        st.markdown(f"""
        <div>
            <span class="badge {disc_class}">{q["discipline"]}</span>
            <span class="badge {type_class}">{q["type"]}</span>
            <span class="badge badge-mcq">{q.get("subtopic", "")}</span>
        </div>
        """, unsafe_allowed_html=True)
        
        # Question Rendering
        if q["type"] == "MCQ":
            st.markdown(f"### Q{curr_idx + 1}. {q['question']}")
            
            # Options
            qid = q["id"]
            user_prev = st.session_state.answers.get(qid, {}).get("selected_idx", None)
            
            selected_option = st.radio(
                "Select your answer:",
                q["options"],
                index=user_prev if user_prev is not None else 0,
                key=f"radio_{qid}_{curr_idx}"
            )
            
            selected_idx = q["options"].index(selected_option)
            
            if st.button("Submit Answer", key=f"sub_{qid}"):
                is_correct = (selected_idx == q["answer"])
                st.session_state.answers[qid] = {
                    "selected_idx": selected_idx,
                    "is_correct": is_correct
                }
                st.rerun()
                
            if qid in st.session_state.answers:
                user_ans = st.session_state.answers[qid]
                if user_ans["is_correct"]:
                    st.success("✅ Correct! Excellent reasoning.")
                else:
                    st.error(f"❌ Incorrect. Correct answer: Option {chr(65 + q['answer'])} ({q['options'][q['answer']]})")
                    
                st.markdown(f'<div class="vignette-box"><strong>Diagnostic Rationale:</strong><br>{q["explanation"]}</div>', unsafe_allowed_html=True)
                
        elif q["type"] == "Conceptual":
            st.markdown(f"### Q{curr_idx + 1}. [Conceptual Clinical Vignette]")
            st.markdown(f'<div class="vignette-box"><strong>Clinical Vignette:</strong><br>{q["vignette"]}</div>', unsafe_allowed_html=True)
            
            st.markdown("#### Mechanistic Questions:")
            for sub_q in q["sub_questions"]:
                st.markdown(f"- {sub_q}")
                
            with st.expander("🔍 Reveal Diagnostic Answer Key & Rationale", expanded=False):
                st.markdown(q["explanation"])
                
            qid = q["id"]
            if st.button("Mark as Reviewed / Understood", key=f"mark_{qid}"):
                st.session_state.answers[qid] = {"selected_idx": 0, "is_correct": True}
                st.success("Marked as reviewed!")
                st.rerun()

        st.markdown('</div>', unsafe_allowed_html=True)
        
        # Navigation Buttons
        col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
        with col_nav1:
            if st.button("⬅️ Previous") and curr_idx > 0:
                st.session_state.current_idx -= 1
                st.rerun()
        with col_nav2:
            st.markdown(f'<div style="text-align:center; padding-top:0.5rem; color:#64748b; font-size:0.9rem;">Question {curr_idx + 1} of {total_q}</div>', unsafe_allowed_html=True)
        with col_nav3:
            if st.button("Next ➡️") and curr_idx < total_q - 1:
                st.session_state.current_idx += 1
                st.rerun()
