import streamlit as st
import streamlit.components.v1 as components
import json

# Set Page Config (Must be first Streamlit command)
st.set_page_config(
    page_title="MedMicro & Pharm Revision Hub",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Minimalist, Cyan & White Aesthetic with Montserrat Typography
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        color: #0f172a;
        background-color: #f8fafc;
    }
    
    /* Main Header styling */
    .main-title {
        font-weight: 700;
        color: #0891b2; /* Deep Cyan */
        font-size: 2rem;
        margin-bottom: 0.2rem;
        letter-spacing: -0.5px;
    }
    .sub-title {
        font-weight: 400;
        color: #64748b;
        font-size: 0.95rem;
        margin-bottom: 1.5rem;
    }
    
    /* Card design */
    .question-card {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.03), 0 2px 4px -1px rgba(0, 0, 0, 0.02);
    }
    
    .badge {
        display: inline-block;
        padding: 0.25rem 0.65rem;
        font-size: 0.75rem;
        font-weight: 600;
        border-radius: 9999px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-right: 0.5rem;
    }
    .badge-bact { background-color: #e0f2fe; color: #0369a1; }
    .badge-immuno { background-color: #f0fdf4; color: #15803d; }
    .badge-pharm { background-color: #fef3c7; color: #b45309; }
    .badge-concept { background-color: #ecfeff; color: #0891b2; border: 1px solid #a5f3fc; }
    .badge-mcq { background-color: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }

    /* Streamlit UI Refinements */
    .stButton>button {
        background-color: #0891b2;
        color: #ffffff;
        font-weight: 600;
        border-radius: 8px;
        border: none;
        padding: 0.5rem 1.25rem;
        transition: all 0.2s ease;
        width: 100%;
    }
    .stButton>button:hover {
        background-color: #0e7490;
        color: #ffffff;
        box-shadow: 0 4px 12px rgba(8, 145, 178, 0.25);
    }

    /* Metric Cards */
    .metric-box {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
    }
    .metric-val {
        font-size: 1.5rem;
        font-weight: 700;
        color: #0891b2;
    }
    .metric-lbl {
        font-size: 0.75rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Responsive tweaks for phone screens */
    @media (max-width: 768px) {
        .main-title { font-size: 1.5rem; }
        .question-card { padding: 1rem; }
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# QUESTION DATABASE (Grounded in Medical Microbiology & Pharmacology Sources)
# -----------------------------------------------------------------------------
QUESTIONS_DB = [
    # --- CONCEPTUAL QUESTIONS ---
    {
        "id": "C1",
        "type": "Conceptual",
        "subject": "Bacteriology",
        "topic": "Gram-Positive Cocci & Staphylococcal Pathogenesis",
        "title": "Staphylococcus aureus Virulence & Immune Evasion",
        "vignette": "A 24-year-old male presents with a purulent wound infection following a cutaneous laceration. Gram stain reveals Gram-positive cocci in clusters, catalase-positive, and coagulase-positive.",
        "questions": [
            "a) Explain the clinical significance of the coagulase test in S. aureus pathogenesis.",
            "b) Describe key virulence factors (Protein A, Alpha-toxin, PVL) and their mechanisms of host immune evasion.",
            "c) State the first-line empirical antibiotic for MSSA vs MRSA, and identify the resistance gene."
        ],
        "answer": """**Comprehensive Diagnostic Answer:**
* **a) Coagulase Significance:** Converts fibrinogen to fibrin, coating bacterial cells with a protective clot that shields them from host phagocytosis and neutrophilic destruction.
* **b) Key Virulence Mechanisms:**
  * **Protein A:** Binds the Fc region of IgG antibodies (IgG1, IgG2, IgG4) in reverse orientation, hiding Fc from phagocyte receptors and preventing opsonophagocytosis.
  * **Alpha-Toxin:** Pore-forming toxin that causes cellular necrosis.
  * **Panton-Valentine Leukocidin (PVL):** Forms pores in leukocyte membranes, leading to severe necrotizing skin and soft tissue lesions.
* **c) Therapeutics & Resistance:**
  * **MSSA:** Cloxacillin / Flucloxacillin or Cefazolin.
  * **MRSA:** Intravenous Vancomycin or Daptomycin.
  * **Resistance Gene:** Conferred by the *mecA* gene encoding **PBP2a** (Penicillin-Binding Protein 2a), which has ultra-low affinity for beta-lactams."""
    },
    {
        "id": "C2",
        "type": "Conceptual",
        "subject": "Bacteriology",
        "topic": "Post-Streptococcal Sequelae",
        "title": "Streptococcus pyogenes Pharyngitis vs. Impetigo Sequelae",
        "vignette": "A pediatric patient develops Acute Rheumatic Fever (ARF) following a sore throat, whereas another child with Streptococcal impetigo develops Acute Post-Streptococcal Glomerulonephritis (APSGN) but never ARF.",
        "questions": [
            "a) Why does Streptococcal pharyngitis lead to acute rheumatic fever, whereas Streptococcal impetigo does not?",
            "b) How does molecular mimicry of M protein drive cardiac valvular damage?"
        ],
        "answer": """**Comprehensive Diagnostic Answer:**
* **a) Tissue Tropism & Sequelae:** Pharyngeal lymphatic drainage triggers a robust systemic antibody response against specific M-protein serotypes. Cutaneous impetigo strains belong to distinct M-protein serotypes that lack the specific cardiac cross-reactive epitopes required to trigger rheumatic fever (though impetigo strains *can* trigger immune-complex driven APSGN).
* **b) Molecular Mimicry Mechanism:** Streptococcal M protein shares structural alpha-helical coiled-coil homology with human **cardiac myosin** and tropomyosin. Cross-reactive IgG antibodies and CD4+ T cells attack cardiac valvular endothelium and endocardium, causing autoimmune endocarditis and chronic mitral valve scarring."""
    },
    {
        "id": "C3",
        "type": "Conceptual",
        "subject": "Bacteriology",
        "topic": "Spore-Forming Anaerobic Toxins",
        "title": "Clostridial Neurotoxin Mechanisms: Botulinum vs. Tetanus",
        "vignette": "Both Clostridium botulinum and Clostridium tetani produce potent zinc-endopeptidase neurotoxins targeting SNARE proteins, yet produce opposite clinical manifestations.",
        "questions": [
            "a) Why does Botulinum neurotoxin produce descending flaccid paralysis, whereas Tetanus neurotoxin causes spastic paralysis?",
            "b) Name the specific neurotransmitters blocked by each toxin."
        ],
        "answer": """**Comprehensive Diagnostic Answer:**
* **a) Action & Transport Dynamics:**
  * **Botulinum Toxin:** Acts peripherally at the neuromuscular junction (NMJ) by cleaving SNARE proteins (SNAP-25 / synaptobrevin), blocking **Acetylcholine (ACh)** release and causing *flaccid paralysis*.
  * **Tetanus Toxin (Tetanospasmin):** Enters peripheral motor axons and undergoes retrograde axonal transport to the spinal cord. It cleaves synaptobrevin in Renshaw inhibitory interneurons, blocking the release of inhibitory neurotransmitters (**GABA and Glycine**), resulting in uninhibited alpha-motor neuron firing and *spastic paralysis* (lockjaw/risus sardonicus)."""
    },
    {
        "id": "C4",
        "type": "Conceptual",
        "subject": "Immunology",
        "topic": "Immune Activation & Pathogenesis",
        "title": "Bacterial Superantigens vs. Conventional Antigens",
        "vignette": "Staphylococcal TSST-1 triggers a massive cytokine storm and shock, activating up to 20% of peripheral CD4+ T cells.",
        "questions": [
            "a) Why are superantigens capable of activating ~20% of peripheral T cells, whereas conventional peptide antigens activate only 0.001%?",
            "b) What primary cytokines drive the resulting systemic cytokine storm?"
        ],
        "answer": """**Comprehensive Diagnostic Answer:**
* **a) Structural Binding Mechanism:** Conventional antigens require processing into discrete peptide fragments presented inside the MHC Class II binding groove to specific T-Cell Receptor (TCR) alpha/beta chains. Superantigens bypass normal antigen processing; they bind **simultaneously to the V-beta region of the TCR** and the outer conserved domain of MHC Class II molecules outside the peptide groove, non-specifically cross-linking helper T cells regardless of antigen specificity.
* **b) Cytokine Cascade:** Massive systemic release of **IL-1, IL-2, TNF-alpha, TNF-beta, and IFN-gamma**, driving capillary leak, hypotension, DIC, and shock."""
    },
    {
        "id": "C5",
        "type": "Conceptual",
        "subject": "Immunology",
        "topic": "Primary Immunodeficiencies",
        "title": "Severe Combined Immunodeficiency (SCID) Genotypes",
        "vignette": "An infant presents with severe opportunistic infections (Pneumocystis jirovecii, Candida), chronic diarrhea, and complete absence of thymic shadow.",
        "questions": [
            "a) Differentiate the molecular defects in X-linked SCID vs. Adenosine Deaminase (ADA) deficiency.",
            "b) Why does ADA deficiency cause toxic buildup leading to pan-lymphocyte apoptosis?"
        ],
        "answer": """**Comprehensive Diagnostic Answer:**
* **a) Genotypic Classifications:**
  * **X-Linked SCID (Most Common):** Mutation in the **IL-2RG** gene encoding the common gamma chain (γc) shared by cytokine receptors for IL-2, 4, 7, 9, 15, and 21 (Phenotype: T⁻ B⁺ NK⁻).
  * **ADA Deficiency (Autosomal Recessive):** Defect in Adenosine Deaminase enzyme required for purine salvage (Phenotype: T⁻ B⁻ NK⁻).
* **b) Metabolic Toxicity:** Lack of ADA causes systemic accumulation of toxic **deoxyadenosine (dATP)**. Intracellular dATP inhibits **Ribonucleotide Reductase**, halting DNA synthesis and inducing widespread apoptosis in developing T, B, and NK progenitor cells."""
    },
    {
        "id": "C6",
        "type": "Conceptual",
        "subject": "Pharmacology",
        "topic": "Cell Wall Inhibitors & Resistance",
        "title": "Beta-Lactam Pharmacodynamics & Vancomycin Resistance",
        "vignette": "A patient with severe hospital-acquired infection is treated with beta-lactam antibiotics, while a VRSA isolate displays altered cell wall precursors.",
        "questions": [
            "a) Why do beta-lactams exhibit time-dependent bactericidal killing (T > MIC)?",
            "b) What structural alteration confers vancomycin resistance in VRSA / VRE isolates?"
        ],
        "answer": """**Comprehensive Diagnostic Answer:**
* **a) Time-Dependent Pharmacodynamics:** Beta-lactams bind Penicillin-Binding Proteins (PBPs) to halt peptidoglycan cross-linking (transpeptidation), which triggers autolysin activation during active bacterial cell division. Maximum bactericidal activity depends on maintaining serum free drug concentrations above the Minimum Inhibitory Concentration (**T > MIC**) for a sufficient duration of the dosing interval.
* **b) Vancomycin Resistance Target:** VRSA/VRE isolates acquire the *vanA* gene cluster, altering cell wall peptidoglycan stem peptide precursors from **D-alanyl-D-alanine** to **D-alanyl-D-lactate**, reducing vancomycin binding affinity by 1,000-fold."""
    },

    # --- MULTIPLE CHOICE QUESTIONS (MCQs) ---
    {
        "id": "M1",
        "type": "MCQ",
        "subject": "Bacteriology",
        "topic": "Staphylococcal Therapeutics",
        "question": "Which antibiotic is the drug of choice for treating systemic infections caused by Methicillin-Resistant Staphylococcus aureus (MRSA)?",
        "options": ["A. Penicillin G", "B. Cloxacillin", "C. Vancomycin", "D. Chloramphenicol", "E. Bacitracin"],
        "correct_index": 2,
        "explanation": "Intravenous Vancomycin is the standard first-line bactericidal glycopeptide antibiotic for systemic MRSA infections. MRSA is resistant to beta-lactams like Penicillin G and Cloxacillin due to PBP2a encoded by mecA."
    },
    {
        "id": "M2",
        "type": "MCQ",
        "subject": "Bacteriology",
        "topic": "Staphylococcal Virulence",
        "question": "Which virulence factor of Staphylococcus aureus binds the Fc region of IgG antibodies, preventing opsonophagocytosis?",
        "options": ["A. Protein A", "B. Alpha-haemolysin", "C. Panton-Valentine Leukocidin (PVL)", "D. Toxic Shock Syndrome Toxin-1 (TSST-1)", "E. Coagulase"],
        "correct_index": 0,
        "explanation": "Protein A is a key cell-wall surface protein of S. aureus that specifically binds the Fc domain of IgG antibodies, hiding Fc from phagocytic Fc receptors and preventing complement activation and opsonophagocytosis."
    },
    {
        "id": "M3",
        "type": "MCQ",
        "subject": "Bacteriology",
        "topic": "Diagnostic Bacteriology",
        "question": "Which biochemical test property differentiates Staphylococcus epidermidis from Staphylococcus saprophyticus?",
        "options": ["A. Coagulase activity", "B. Novobiocin sensitivity (S. epidermidis is sensitive; S. saprophyticus is resistant)", "C. Catalase activity", "D. Beta-hemolysis on blood agar", "E. Mannitol fermentation"],
        "correct_index": 1,
        "explanation": "Both organisms are coagulase-negative staphylococci (CoNS). S. epidermidis is Novobiocin sensitive (zone >= 16mm), whereas S. saprophyticus (a common cause of UTI in young females) is Novobiocin resistant."
    },
    {
        "id": "M4",
        "type": "MCQ",
        "subject": "Immunology",
        "topic": "Primary Immunodeficiencies",
        "question": "An 8-month-old male infant presents with recurrent pyogenic sinopulmonary infections and absent B cells. Diagnosis confirms Bruton's X-linked Agammaglobulinemia (XLA). Which gene is mutated?",
        "options": ["A. BTK (Bruton Tyrosine Kinase)", "B. ADA (Adenosine Deaminase)", "C. CD40L", "D. WASP", "E. STAT3"],
        "correct_index": 0,
        "explanation": "Bruton's XLA is caused by inactivating mutations in the BTK gene (Bruton Tyrosine Kinase), which blocks pre-B cell receptor signaling and prevents B-cell maturation beyond the pre-B stage, leading to profound pan-hypogammaglobulinemia."
    },
    {
        "id": "M5",
        "type": "MCQ",
        "subject": "Immunology",
        "topic": "Hypersensitivity Reactions",
        "question": "Autoimmune Hemolytic Anemia and Goodpasture Syndrome are classic clinical examples of which type of hypersensitivity reaction?",
        "options": ["A. Type I (IgE-mediated)", "B. Type II (Cytotoxic antibody-mediated)", "C. Type III (Immune complex-mediated)", "D. Type IV (Delayed-type cell-mediated)", "E. Type V (Stimulatory)"],
        "correct_index": 1,
        "explanation": "Type II hypersensitivity involves IgM or IgG autoantibodies binding directly to cell-surface or tissue-bound antigens (e.g. RBC membrane in AIHA, or alpha-3 chain of Type IV collagen in Goodpasture syndrome), activating complement and phagocytosis."
    },
    {
        "id": "M6",
        "type": "MCQ",
        "subject": "Pharmacology",
        "topic": "Beta-Lactam Synergists",
        "question": "Imipenem is co-administered with Cilastatin in clinical practice primarily to:",
        "options": ["A. Inhibit bacterial beta-lactamase enzymes", "B. Inhibit renal dehydropeptidase-I in proximal tubules", "C. Increase blood-brain barrier penetration", "D. Prevent ototoxicity and nephrotoxicity", "E. Enhance intestinal oral absorption"],
        "correct_index": 1,
        "explanation": "Imipenem is rapidly hydrolyzed and inactivated by renal dehydropeptidase-I in human proximal tubules into nephrotoxic metabolites. Cilastatin is a specific dehydropeptidase-I inhibitor co-formulated to prevent renal breakdown."
    },
    {
        "id": "M7",
        "type": "MCQ",
        "subject": "Pharmacology",
        "topic": "Glycopeptide Adverse Effects",
        "question": "Rapid intravenous infusion of Vancomycin can trigger 'Red Man Syndrome'. What is the underlying mediator mechanism?",
        "options": ["A. IgE-mediated anaphylactic mast cell degranulation", "B. Direct non-immunologic release of histamine from mast cells and basophils", "C. Serotonin surge", "D. Type III immune complex deposition in skin capillaries", "E. Bradykinin accumulation"],
        "correct_index": 1,
        "explanation": "Red Man Syndrome is a rate-dependent pseudoallergic reaction caused by direct non-IgE-mediated histamine release triggered by rapid IV infusion of Vancomycin. It is prevented by slowing infusion rates (>= 60 minutes) and administering antihistamines."
    },
    {
        "id": "M8",
        "type": "MCQ",
        "subject": "Pharmacology",
        "topic": "Tetracycline Absorption",
        "question": "Oral bioavailability of Tetracyclines (e.g., Doxycycline) is significantly reduced when co-administered with:",
        "options": ["A. Acidic fruit juices", "B. Antacids, milk, or supplements containing Ca2+, Mg2+, or Fe2+", "C. High-fat meals", "D. Probenecid", "E. Vitamin C"],
        "correct_index": 1,
        "explanation": "Tetracyclines chelate multivalent metallic cations (Ca2+, Mg2+, Al3+, Fe2+), forming insoluble, non-absorbable complexes in the intestinal lumen that drastically impair drug absorption."
    },
    {
        "id": "M9",
        "type": "MCQ",
        "subject": "Pharmacology",
        "topic": "Antifungal Pharmacology",
        "question": "Azole antifungals (such as Fluconazole and Itraconazole) exert fungistatic activity by inhibiting which fungal cytochrome P450 enzyme?",
        "options": ["A. 1,3-beta-D-glucan synthase", "B. Squalene epoxidase", "C. 14-alpha-demethylase", "D. Cytosine deaminase", "E. Thymidylate synthase"],
        "correct_index": 2,
        "explanation": "Azoles inhibit fungal lanosterol 14-alpha-demethylase (a CYP450 enzyme), blocking the conversion of lanosterol to ergosterol, which disrupts fungal cell membrane structure and function."
    }
]

# -----------------------------------------------------------------------------
# AUTOMATIC PROGRESS SAVING VIA LOCALSTORAGE (JS BRIDGE)
# -----------------------------------------------------------------------------
# JavaScript component to save/retrieve session state from browser localStorage
JS_PERSISTENCE = """
<script>
const SAVE_KEY = "med_revision_progress_v1";

function saveProgressToStorage(data) {
    try {
        localStorage.setItem(SAVE_KEY, JSON.stringify(data));
    } catch (e) {
        console.error("Failed to save progress", e);
    }
}

function loadProgressFromStorage() {
    try {
        const raw = localStorage.getItem(SAVE_KEY);
        if (raw) {
            window.parent.postMessage({type: "LOAD_PROGRESS", data: JSON.parse(raw)}, "*");
        }
    } catch (e) {
        console.error("Failed to load progress", e);
    }
}

// Auto load on init
document.addEventListener("DOMContentLoaded", loadProgressFromStorage);
</script>
"""
components.html(JS_PERSISTENCE, height=0)

# Initialize Session State Variables
if "answered_q" not in st.session_state:
    st.session_state.answered_q = {}  # {q_id: {"user_ans": idx, "correct": bool}}
if "bookmarks" not in st.session_state:
    st.session_state.bookmarks = set()
if "score" not in st.session_state:
    st.session_state.score = 0
if "total_mcq_done" not in st.session_state:
    st.session_state.total_mcq_done = 0

# -----------------------------------------------------------------------------
# HEADER & SIDEBAR CONTROLS
# -----------------------------------------------------------------------------
st.markdown('<div class="main-title">🔬 MedMicro & Pharm Revision Hub</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Comprehensive Question Bank Grounded in Medical Microbiology & Pharmacology</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Study Controls")
    
    # Mode Selector: Conceptual, MCQs, or Both
    study_mode = st.radio(
        "Select Revision Mode:",
        ["Both Formats (Combined)", "📘 Conceptual Questions Only", "📝 MCQs Only"],
        index=0
    )
    
    # Subject Filter
    subject_filter = st.selectbox(
        "Filter by Subject:",
        ["All Subjects", "Bacteriology", "Immunology", "Pharmacology"]
    )
    
    st.markdown("---")
    
    # Live Progress Metrics
    st.subheader("📊 Your Progress")
    mcq_total = len([q for q in QUESTIONS_DB if q["type"] == "MCQ"])
    concept_total = len([q for q in QUESTIONS_DB if q["type"] == "Conceptual"])
    
    col_m1, col_m2 = st.columns(2)
    with col_m1:
        st.markdown(f'<div class="metric-box"><div class="metric-val">{st.session_state.score}/{st.session_state.total_mcq_done}</div><div class="metric-lbl">MCQ Score</div></div>', unsafe_allow_html=True)
    with col_m2:
        accuracy = int((st.session_state.score / st.session_state.total_mcq_done * 100)) if st.session_state.total_mcq_done > 0 else 0
        st.markdown(f'<div class="metric-box"><div class="metric-val">{accuracy}%</div><div class="metric-lbl">Accuracy</div></div>', unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    completed_cnt = len(st.session_state.answered_q)
    total_db_cnt = len(QUESTIONS_DB)
    st.progress(completed_cnt / total_db_cnt if total_db_cnt > 0 else 0)
    st.caption(f"Completed {completed_cnt} of {total_db_cnt} total revision modules.")

    st.markdown("---")
    if st.button("🔄 Reset Progress"):
        st.session_state.answered_q = {}
        st.session_state.bookmarks = set()
        st.session_state.score = 0
        st.session_state.total_mcq_done = 0
        st.rerun()

# -----------------------------------------------------------------------------
# FILTERING LOGIC
# -----------------------------------------------------------------------------
filtered_questions = QUESTIONS_DB

if study_mode == "📘 Conceptual Questions Only":
    filtered_questions = [q for q in filtered_questions if q["type"] == "Conceptual"]
elif study_mode == "📝 MCQs Only":
    filtered_questions = [q for q in filtered_questions if q["type"] == "MCQ"]

if subject_filter != "All Subjects":
    filtered_questions = [q for q in filtered_questions if q["subject"] == subject_filter]

# -----------------------------------------------------------------------------
# QUESTION DISPLAY RENDERER
# -----------------------------------------------------------------------------
if not filtered_questions:
    st.warning("No questions match your current sidebar filters. Please adjust your selection.")
else:
    for idx, q in enumerate(filtered_questions, start=1):
        q_id = q["id"]
        
        # Badge Styling
        subj_class = "badge-bact" if q["subject"] == "Bacteriology" else ("badge-immuno" if q["subject"] == "Immunology" else "badge-pharm")
        type_class = "badge-concept" if q["type"] == "Conceptual" else "badge-mcq"
        
        st.markdown(f'''
        <div class="question-card">
            <span class="badge {subj_class}">{q["subject"]}</span>
            <span class="badge {type_class}">{q["type"]}</span>
            <small style="color: #64748b; font-weight: 500;">Topic: {q.get("topic", "General")}</small>
        </div>
        ''', unsafe_allow_html=True)
        
        # --- RENDER CONCEPTUAL QUESTION CARD ---
        if q["type"] == "Conceptual":
            st.markdown(f"### Q{idx}. {q['title']}")
            st.markdown(f"**Clinical Vignette / Context:**  \n*{q['vignette']}*")
            
            st.markdown("**Core Questions:**")
            for sub_q in q["questions"]:
                st.markdown(f"- {sub_q}")
                
            # Expandable Detailed Solution / Answer Key
            with st.expander("💡 Reveal Clinical Answer Key & Diagnostic Mechanism"):
                st.markdown(q["answer"])
                
            # Checkbox to mark as reviewed
            is_done = q_id in st.session_state.answered_q
            if st.checkbox("Mark as Reviewed", value=is_done, key=f"check_{q_id}"):
                st.session_state.answered_q[q_id] = True
            elif q_id in st.session_state.answered_q and not is_done:
                del st.session_state.answered_q[q_id]
                
        # --- RENDER MCQ QUESTION CARD ---
        elif q["type"] == "MCQ":
            st.markdown(f"### Q{idx}. {q['question']}")
            
            # Form for MCQ Selection
            saved_state = st.session_state.answered_q.get(q_id, None)
            default_index = saved_state["user_ans"] if saved_state else 0
            
            user_choice = st.radio(
                "Select your answer:",
                q["options"],
                index=default_index,
                key=f"radio_{q_id}",
                disabled=(saved_state is not None)
            )
            
            col_b1, col_b2 = st.columns([1, 4])
            with col_b1:
                if saved_state is None:
                    if st.button("Submit Answer", key=f"sub_{q_id}"):
                        selected_idx = q["options"].index(user_choice)
                        is_correct = (selected_idx == q["correct_index"])
                        
                        st.session_state.answered_q[q_id] = {
                            "user_ans": selected_idx,
                            "correct": is_correct
                        }
                        st.session_state.total_mcq_done += 1
                        if is_correct:
                            st.session_state.score += 1
                        st.rerun()
                else:
                    if saved_state["correct"]:
                        st.success("✅ Correct Answer!")
                    else:
                        st.error(f"❌ Incorrect. Correct choice: **{q['options'][q['correct_index']]}**")
                        
            # Show Explanation if answered
            if saved_state is not None:
                with st.expander("📖 View Rationale & Clinical Explanation", expanded=True):
                    st.write(q["explanation"])
                    
        st.markdown("---")

# Footer
st.markdown("""
<div style="text-align: center; color: #94a3b8; font-size: 0.8rem; margin-top: 3rem;">
    Medical Microbiology & Pharmacology Revision Tool • Minimalist Cyan Theme • Responsive Mobile & Desktop Layout
</div>
""", unsafe_allow_html=True)
