from dotenv import load_dotenv
load_dotenv()

from utils.audio_processor import process_input
from core.transcriber import transcrib_all
from core.summarizer import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decision, extract_questions
from core.rag_engien import build_rag_chain, ask_question


def run_pipeline(source : str ,language:str = "english")->dict:

    print("starting AI video Assistant")

    chunks = process_input(source)
    transcript = transcrib_all(chunks, language)

    print(f"raw transcription(first 300 characters){transcript[:300]}")

    title = generate_title(transcript)

    summary = summarize(transcript)

    action_item = extract_action_items(transcript)

    decisions = extract_key_decision(transcript)

    questions = extract_questions(transcript)

    rag_chain = build_rag_chain(transcript)

    return {
    "title": title,
    "transcript": transcript,
    "summary": summary,
    "action_items": action_item,
    "key_decisions": decisions,
    "open_questions": questions,
    "rag_chain": rag_chain,
    }


if __name__ =="__main__":
    source = input("enter youtube url or local file path : ").strip()
    language = input("language(english/Hinglish)").strip() or "english"
    result = run_pipeline(source , language)


    print("\n" + "=" * 60)
    print(f" Title: {result['title']}")
    print(f"\n Summary:\n{result['summary']}")
    print(f"\n Action Items:\n{result['action_items']}")
    print(f"\n Key Decisions:\n{result['key_decisions']}")
    print(f"\n Open Questions:\n{result['open_questions']}")
    print("=" * 60)

    # Phase 2 — Chat with your meeting via RAG
    print("\n Chat with your meeting (type 'exit' to quit)\n")
    rag_chain = result["rag_chain"]
    while True:
        question = input("You: ").strip()
        if question.lower() in ["exit", "quit", "q"]:
            print(" Goodbye!")
            break
        if not question:
            continue
        answer = ask_question(rag_chain, question)
        print(f"\nAssistant: {answer}\n")