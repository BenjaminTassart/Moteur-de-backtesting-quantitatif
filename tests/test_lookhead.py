import src.features as ft
import pandas as pd

fausse_data1 = pd.DataFrame(
    {
        "Close": [
            100, 102, 101, 103, 105, 104, 102, 106, 108, 107,
            109, 110, 108, 105, 103, 101, 104, 106, 105, 108,
            110, 113, 115, 112, 109, 111, 114, 116, 113, 115,
            117, 119, 116, 114, 112, 113, 114, 115, 117, 119,
            120, 123, 121, 125, 124, 122, 126, 128, 127, 130,
            132, 129, 125, 123, 126, 128, 131, 133, 130, 135
        ]
    },
    index=pd.bdate_range("2026-01-05", periods=60)
)

fausse_data2 = pd.DataFrame(
    {
        "Close": [
            100, 102, 101, 103, 105, 104, 102, 106, 108, 107,
            109, 110, 108, 105, 103, 101, 104, 106, 105, 108,
            110, 113, 115, 112, 109, 111, 114, 116, 113, 115,
            117, 119, 116, 114, 112, 113, 114, 115, 117, 119,
            85, 78, 92, 65, 110, 150, 145, 180, 125, 95,
            70, 55, 80, 130, 200, 175, 160, 100, 75, 50
        ]
    },
    index=pd.bdate_range("2026-01-05", periods=60)
)

def test_lookahead():

    rendement1 = ft.rendement_1J(fausse_data1)
    rendement5 = ft.rendement_5J(fausse_data1)
    rendement30 = ft.rendement_30J(fausse_data1)
    ecart_type = ft.ecart_type_glissant(fausse_data1)
    z_score = ft.z_score_glissant(fausse_data1)

    autre_redement1 = ft.rendement_1J(fausse_data2)
    autre_redement5 = ft.rendement_5J(fausse_data2)
    autre_redement30 = ft.rendement_30J(fausse_data2)
    autre_ecart_type = ft.ecart_type_glissant(fausse_data2)
    autre_z_score = ft.z_score_glissant(fausse_data2)

    pd.testing.assert_frame_equal(rendement1.iloc[:40],autre_redement1.iloc[:40])
    pd.testing.assert_frame_equal(rendement5.iloc[:40],autre_redement5.iloc[:40])
    pd.testing.assert_frame_equal(rendement30.iloc[:40],autre_redement30.iloc[:40])
    pd.testing.assert_series_equal(ecart_type.iloc[:40],autre_ecart_type.iloc[:40])
    pd.testing.assert_series_equal(z_score.iloc[:40],autre_z_score.iloc[:40])