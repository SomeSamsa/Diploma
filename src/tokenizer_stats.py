"""Tokenizer statistics for the Kyrgyz mmBERT project (same code as notebook 01)."""
import re

WORD_RE = re.compile(r"\w+(?:[-\'’]\w+)*", re.UNICODE)

def pieces_per_word(offsets, spans):
    """For each word span, count the tokens that overlap it (two-pointer walk)."""
    counts, j, n = [], 0, len(offsets)
    for ws, we in spans:
        while j < n and offsets[j][1] <= ws:
            j += 1
        k, c = j, 0
        while k < n and offsets[k][0] < we:
            s, e = offsets[k]
            if e > s and e > ws:
                c += 1
            k += 1
        counts.append(max(c, 1))
    return counts

def text_stats(tok, texts):
    n_words = n_tokens = n_chars = n_unk = n_split = 0
    word_pieces = []
    for text in texts:
        enc = tok(text, add_special_tokens=False, return_offsets_mapping=True)
        ids, offsets = enc["input_ids"], enc["offset_mapping"]
        spans = [m.span() for m in WORD_RE.finditer(text)]
        counts = pieces_per_word(offsets, spans)
        n_words += len(spans)
        n_tokens += len(ids)
        n_chars += len(text)
        n_split += sum(c > 1 for c in counts)
        if tok.unk_token_id is not None:
            n_unk += sum(i == tok.unk_token_id for i in ids)
        word_pieces += [(text[s:e], c) for (s, e), c in zip(spans, counts)]
    return {
        "words": n_words,
        "tokens": n_tokens,
        "fertility": sum(c for _, c in word_pieces) / max(n_words, 1),
        "split_rate_%": 100 * n_split / max(n_words, 1),
        "chars_per_token": n_chars / max(n_tokens, 1),
        "unk_rate_%": 100 * n_unk / max(n_tokens, 1),
    }, word_pieces
