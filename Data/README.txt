data_full.csv : คือ ข้อมูลฉบับเต็ม 7597 แถว มีคอลัมน์ Message,Hatespeech,Sentiment สำหรับอ้างอิงชุดย่อ
- Message : ข้อความที่เป็น Hate Speech ในภาษาไทย
- Hatespeech : Label Hate Speech 2 class (nonhatespeech, hatespeech)
- Sentiment : Label Sentiment 3 class (Neutral, Negative, Positive)

----------------------------------------------------------------------------------------------------

data_pair.csv : คือข้อมูลฉบับย่อ 300 แถว ที่ถูกทำให้เป็นคู่กัน มีคอลัมน์ id,text_a,text_b,label,source_label,generation_source สำหรับฝึก LLM ทุกตัว
- id : รหัสข้อความ
- text_a : ข้อความก่อนทำให้เป็นตรงกันข้าม Label
- text_b : ข้อความหลังทำให้เป็นตรงกันข้าม Label
- label : Label Hate Speech 2 class (0, 1) 0 = text_a เป็น Hate Speech, 1 = text_b เป็น Hate Speech
- source_label : Label Hate Speech เดิม2 class (nonhatespeech, hatespeech)
- generation_source : แหล่งที่มาของข้อความตรงกันข้าม Label

----------------------------------------------------------------------------------------------------

data_normal.csv : คือ ข้อมูลฉบับเต็ม 300 แถว มีคอลัมน์ id,source_text,label สำหรับฝึก LLM และ BERT ทุกตัว
- id : รหัสข้อความ
- source_text : ข้อความที่เป็น Hate Speech ในภาษาไทย
- label : Label Hate Speech 2 class (nonhatespeech, hatespeech)
