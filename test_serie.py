from serie import gerar_serie, media, desvio_padrao


def test_media_conhecida():
    assert media([10, 20, 30]) == 20


def test_desvio_conhecido():
    assert desvio_padrao([10, 10, 10]) == 0


def test_serie_tem_48_medidas():
    assert len(gerar_serie()) == 48


def test_anomalia_nas_horas_40_a_42():
    dados = gerar_serie()
    assert dados[40] < 20
    assert dados[41] < 20
    assert dados[42] < 20