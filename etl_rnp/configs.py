from datetime import datetime

from utils.validacoes import validar_competencia

ano = datetime.today().year
mes = datetime.today().month

COMPETENCIAATUAL = validar_competencia(int(f"{ano}{mes:02d}"))

# Parâmetros para extração dos dados da RNP
UNIMEDEXECDE = 611
UNIMEDEXECATE = 635
TIPOPREST = 0
PAGGERADO = 'S'
