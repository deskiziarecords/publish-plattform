import pytest
from src.core.engine import PublishEngine
from src.core.exceptions import PublishError

@pytest.fixture
def engine():
    return PublishEngine()

@pytest.mark.asyncio
async def test_engine_initialization(engine):
    assert engine.adapters == {}
    assert engine.queue is not None
    
@pytest.mark.asyncio
async def test_register_adapter(engine):
    mock_adapter = object()
    engine.register_adapter("test", mock_adapter)
    assert "test" in engine.adapters
    assert engine.adapters["test"] == mock_adapter
