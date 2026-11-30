"""Regras de validação de parâmetros da ETL RNP."""


def validar_competencia(competencia):
    """Valida a competência no formato AAAAMM (ex.: 202611).

    Regra (Issue #2): a extração só pode rodar para uma competência com
    ano de 4 dígitos (>= 2000) e mês entre 01 e 12. Competências inválidas
    são recusadas com ValueError antes de qualquer acesso ao banco.
    """
    if isinstance(competencia, bool) or not isinstance(competencia, int):
        raise ValueError(f"Competência deve ser inteira no formato AAAAMM: {competencia!r}")

    ano, mes = divmod(competencia, 100)

    if ano < 2000 or ano > 9999:
        raise ValueError(f"Ano inválido na competência {competencia}")

    if mes < 1 or mes > 12:
        raise ValueError(f"Mês inválido na competência {competencia}")

    return competencia
