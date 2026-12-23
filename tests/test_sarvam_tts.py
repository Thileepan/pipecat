#
# Copyright (c) 2024-2026, Daily
#
# SPDX-License-Identifier: BSD 2-Clause License
#

import pytest

from pipecat.services.sarvam.tts import (
    SARVAM_TTS_SPEAKERS_V4_FLASH,
    TTS_MODEL_CONFIGS,
    SarvamHttpTTSService,
    SarvamTTSModel,
    SarvamTTSService,
    get_speakers_for_model,
)


def test_v4_flash_model_is_registered():
    assert SarvamTTSModel.BULBUL_V4_FLASH == "bulbul:v4-flash"
    config = TTS_MODEL_CONFIGS["bulbul:v4-flash"]
    assert config.default_speaker == "shubh_enhi_ads"
    assert config.default_speaker in SARVAM_TTS_SPEAKERS_V4_FLASH
    assert config.pace_range == (0.5, 2.0)


def test_v4_flash_speakers_include_tamil_and_english_personas():
    speakers = get_speakers_for_model("bulbul:v4-flash")
    assert len(speakers) == len(set(speakers))
    assert {"gokul_ta_narration", "vijay_ta_narration", "simran_en_customer"} <= set(speakers)
    assert "shubh" not in speakers


def test_websocket_service_accepts_v4_flash():
    service = SarvamTTSService(
        api_key="test-key",
        settings=SarvamTTSService.Settings(model="bulbul:v4-flash"),
    )
    assert "model=bulbul:v4-flash" in service._websocket_url
    assert service._settings.voice == "shubh_enhi_ads"
    assert service._settings.enable_preprocessing is True


def test_http_service_accepts_v4_flash():
    service = SarvamHttpTTSService(
        api_key="test-key",
        aiohttp_session=None,
        settings=SarvamHttpTTSService.Settings(model="bulbul:v4-flash", voice="vijay_ta_narration"),
    )
    assert service._settings.voice == "vijay_ta_narration"


def test_unknown_model_is_still_rejected():
    with pytest.raises(ValueError):
        SarvamTTSService(
            api_key="test-key",
            settings=SarvamTTSService.Settings(model="bulbul:v9"),
        )
