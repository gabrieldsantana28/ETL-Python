import pytest

from utils.validacoes import validar_competencia


@pytest.mark.parametrize("competencia", [202601, 202611, 202612, 200001])
def test_aceita_competencia_valida(competencia):
    assert validar_competencia(competencia) == competencia


@pytest.mark.parametrize("competencia", [202600, 202613, 202699, 199912, 2026])
def test_recusa_competencia_invalida(competencia):
    with pytest.raises(ValueError):
        validar_competencia(competencia)


@pytest.mark.parametrize("competencia", ["202611", 202611.0, None, True])
def test_recusa_competencia_que_nao_e_inteira(competencia):
    with pytest.raises(ValueError):
        validar_competencia(competencia)


def test_configs_usa_competencia_valida():
    from configs import COMPETENCIAATUAL

    assert validar_competencia(COMPETENCIAATUAL) == COMPETENCIAATUAL
