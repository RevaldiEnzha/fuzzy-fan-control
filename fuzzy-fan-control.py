import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

suhu=ctrl.Antecedent(np.arange(0,41,1), 'suhu')
kelembapan=ctrl.Antecedent(np.arange(0,101,1), 'kelembapan')
kecepatanKipas=ctrl.Consequent(np.arange(0,101,1),'kecepatanKipas')

suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 15])
suhu['Sedang'] = fuzz.trimf(suhu.universe, [10, 20, 30])
suhu['Panas'] = fuzz.trimf(suhu.universe, [25, 40, 40])

kelembapan['kering']=fuzz.trapmf(kelembapan.universe, [0, 0, 20, 40])
kelembapan['sedang']=fuzz.trimf(kelembapan.universe, [30, 55, 75])
kelembapan['lembap']=fuzz.trapmf(kelembapan.universe, [60, 80, 100, 100])

kecepatanKipas['lambat']=fuzz.trapmf(kecepatanKipas.universe, [0, 0, 20, 45])
kecepatanKipas['sedang']=fuzz.trimf(kecepatanKipas.universe, [30, 55, 75])
kecepatanKipas['cepat']=fuzz.trapmf(kecepatanKipas.universe, [60, 80, 100, 100])

aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['kering'], kecepatanKipas['lambat'])
aturan2 = ctrl.Rule(suhu['Sedang'] & kelembapan['sedang'], kecepatanKipas['sedang'])
aturan3 = ctrl.Rule(suhu['Panas']  & kelembapan['lembap'], kecepatanKipas['cepat'])

engine=ctrl.ControlSystem([aturan1,aturan2,aturan3])
sistem=ctrl.ControlSystemSimulation(engine)

sistem.input['suhu'] = 30
sistem.input['kelembapan'] = 70
sistem.compute()

print(sistem.output['kecepatanKipas'])
kecepatanKipas.view(sim=sistem)
input("Tekan ENTER untuk melanjutkan")