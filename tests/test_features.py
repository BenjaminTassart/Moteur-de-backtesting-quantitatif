from src.features import rendement, z_score_glissant,ecart_type_glissant
import src.data_loader
import pandas as pd
import pytest as pt


def test_rendement1J():

    fausse_data = pd.DataFrame({"Close":[120,110]},index=pd.to_datetime(["2026-01-01","2026-01-02"]))

    rendement_1 = rendement(fausse_data,1)
    assert rendement_1["rendement"].iloc[1] == (110/120 - 1)

    verif_df = pd.DataFrame({"Close":[120,110]},index=pd.to_datetime(["2026-01-01","2026-01-02"]))
    pd.testing.assert_frame_equal(verif_df,fausse_data)

    fausse_data = pd.DataFrame({"Close": list(range(100, 106))},index=pd.bdate_range("2026-01-05", periods=6),)

    rendement_5 = rendement(fausse_data,5)
    assert rendement_5["rendement"].iloc[5] == pt.approx(0.05)

    verif_df = pd.DataFrame({"Close": list(range(100, 106))},index=pd.bdate_range("2026-01-05", periods=6),)
    pd.testing.assert_frame_equal(verif_df,fausse_data)

    fausse_data = pd.DataFrame({"Close": list(range(100, 131))},index=pd.bdate_range("2026-01-05", periods=31))

    rendement_30 = rendement(fausse_data,30)
    assert rendement_30["rendement"].iloc[30] == pt.approx(0.3)

    verif_df = pd.DataFrame({"Close": list(range(100, 131))},index=pd.bdate_range("2026-01-05", periods=31))
    pd.testing.assert_frame_equal(verif_df,fausse_data)

def test_ecart_type_glissant():
        
    fausse_data = pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)

    ecart_type = ecart_type_glissant(fausse_data)
    print(ecart_type)
    assert ecart_type.iloc[-1]==pt.approx(0.0559017)

    verif_df =  pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)
    pd.testing.assert_frame_equal(verif_df,fausse_data)

def test_z_score_glissant():
        
    fausse_data = pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)

    z_score = z_score_glissant(fausse_data)
    print(z_score)
    assert z_score.iloc[-1]==pt.approx(4.2485292)

    verif_df = pd.DataFrame({"Close": [100] * 20 + [125]},index=pd.bdate_range("2026-01-05", periods=21),)
    pd.testing.assert_frame_equal(verif_df,fausse_data)