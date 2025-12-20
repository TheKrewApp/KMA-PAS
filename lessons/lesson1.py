from kma_pas import load_rdata, freq_rel, freq_abs
from kma_pas.frequency import freq_cum

if __name__ == "__main__":
    data = load_rdata("data/Kojeni.RData")
    print(freq_abs(data['Kojeni']['Hoch']))
    print(freq_rel(data['Kojeni']['Hoch']))
    print(freq_cum(data['Kojeni']['Hoch']))

    print(type(data['Kojeni']['Hoch']))

