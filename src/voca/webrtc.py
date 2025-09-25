from __future__ import annotations

import asyncio
from typing import Optional, Callable

import av
import numpy as np
from aiortc import RTCPeerConnection, MediaStreamTrack


class AudioSinkTrack(MediaStreamTrack):
    kind = "audio"

    def __init__(self, track: MediaStreamTrack, on_pcm16: Callable[[np.ndarray], None], sample_rate: int = 16000):
        super().__init__()
        self._track = track
        self._on_pcm16 = on_pcm16
        self._sample_rate = sample_rate

    async def recv(self):
        frame = await self._track.recv()
        # Convert to mono 16k int16
        pcm = frame.to_ndarray(format="s16")
        # pcm shape: (samples, channels). Mix to mono if needed
        if pcm.ndim == 2 and pcm.shape[1] > 1:
            pcm = pcm.mean(axis=1).astype(pcm.dtype)
        if isinstance(frame, av.AudioFrame):
            pass
        # Callback out
        self._on_pcm16(pcm)
        return frame


class WebRTCClient:
    def __init__(self):
        self.pc: Optional[RTCPeerConnection] = None

    async def connect(self):
        self.pc = RTCPeerConnection()
        # In a real integration, you'd negotiate SDP with a gateway and attach remote tracks

    async def close(self):
        if self.pc:
            await self.pc.close()
            self.pc = None


