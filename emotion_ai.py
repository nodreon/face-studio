import numpy as np
from functools import lru_cache
import traceback


def _torch_uyum():
    # Yeni PyTorch'ta torch.jit.script yok; transformers 4.48 DeBERTa bunu dekoratör olarak kullanıyor.
    import torch
    if not hasattr(torch.jit, 'script'):
        torch.jit.script = lambda f=None, *a, **k: f if f is not None else (lambda g: g)
AUDIO='superb/wav2vec2-base-superb-er'
TEXT='MoritzLaurer/mDeBERTa-v3-base-mnli-xnli'
LABELS={'neutral':0,'happy':1,'sad':2,'angry':3,'surprised':4,'afraid':5,'disgusted':6,'worried':7,'excited':18,'relieved':23}
@lru_cache(maxsize=4)
def model(kind, offline=True):
    # Direct model imports expose underlying dependency errors.
    if kind=='audio':
        from transformers import AutoFeatureExtractor
        from transformers.models.wav2vec2.modeling_wav2vec2 import Wav2Vec2ForSequenceClassification
        return Wav2Vec2ForSequenceClassification.from_pretrained(AUDIO,local_files_only=offline).eval(), AutoFeatureExtractor.from_pretrained(AUDIO,local_files_only=offline)
    _torch_uyum()
    from transformers import AutoTokenizer
    from transformers.models.deberta_v2.modeling_deberta_v2 import DebertaV2ForSequenceClassification
    return DebertaV2ForSequenceClassification.from_pretrained(TEXT,local_files_only=offline).eval(), AutoTokenizer.from_pretrained(TEXT,local_files_only=offline)
def audio_scores(samples,offline=True):
    import torch
    m,f=model('audio',offline)
    with torch.inference_mode():
        probs=m(**f(samples,sampling_rate=16000,return_tensors='pt')).logits[0].softmax(-1).tolist()
    amap={'neu':0,'hap':1,'sad':2,'ang':3,'neutral':0,'happy':1,'angry':3}
    return {amap[str(m.config.id2label[i]).lower()]:v for i,v in enumerate(probs) if str(m.config.id2label[i]).lower() in amap}
def text_scores(text,offline=True):
    import torch
    m,t=model('text',offline)
    labels=list(LABELS)
    idx=next(i for k,i in m.config.label2id.items() if k.lower().startswith('entail'))
    inputs=t([text]*len(labels),['The speaker feels '+k+'.' for k in labels],padding=True,truncation=True,max_length=512,return_tensors='pt')
    with torch.inference_mode(): probs=m(**inputs).logits[:,idx].softmax(0).tolist()
    return dict(zip(LABELS.values(),probs))
def classify(samples,text):
    ap={};bp={};errors=[]
    for name,fn,arg in [('audio',audio_scores,samples),('text',text_scores,text)]:
        try:
            scores=fn(arg)
            if name=='audio': ap=scores
            else: bp=scores
        except Exception as e: errors.append(name+': '+str(e))
    if not ap and not bp: raise RuntimeError('; '.join(errors))
    ai=max(ap,key=ap.get) if ap else 0;bi=max(bp,key=bp.get) if bp else 0
    scores={k:.6*ap.get(k,0)+.4*bp.get(k,0) for k in ap.keys()|bp.keys()} if ap and bp else ap or bp
    return dict(emotion=max(scores,key=scores.get),tone=ai,text_emotion=bi,tone_score=ap.get(ai,0),text_score=bp.get(bi,0),warning='; '.join(errors))
if __name__=='__main__':
    failed=False
    for k,fn,arg in [('audio',audio_scores,np.zeros(16000,dtype=np.float32)),('text',text_scores,'Bugun cok mutluyum.')]:
        try:
            try: result=fn(arg,True)
            except OSError: result=fn(arg,False)
            print(k,'inference OK',result)
        except Exception:
            failed=True; traceback.print_exc()
    raise SystemExit(int(failed))
