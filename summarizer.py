from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

def summarize_text(text):

    parser = PlaintextParser.from_string(
        text,
        Tokenizer("english")
    )

    sentences = list(parser.document.sentences)
    total_sentences = len(sentences)

    ratio = 0.2
    summary_size = int(total_sentences * ratio)

    if summary_size < 1:
        summary_size = 1

    summarizer = TextRankSummarizer()

    summary = summarizer(
        parser.document,
        summary_size
    )

    result = ""

    for sentence in summary:
        result += str(sentence) + " "

    return result