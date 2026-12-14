import os
import struct

from client import StubProc
from tests.conftest import Device
from tests.zcl_consts import ZCL_ATTR_BASIC_MODEL_ID, ZCL_CLUSTER_BASIC

OLD = "oldmanuf;OLDMODEL;SB6u;RB5;M;"
NVM = "./stub_nvm_data"


def model_id(proc):
    return Device(proc).read_zigbee_attr(1, ZCL_CLUSTER_BASIC, ZCL_ATTR_BASIC_MODEL_ID)


def test_stored_config_is_dropped_when_upgrading_from_an_older_version():
    with StubProc(device_config=OLD) as proc:
        assert "OLDMODEL" in model_id(proc)
    # Same build again: stored config is kept
    with StubProc() as proc:
        assert "OLDMODEL" in model_id(proc)
    # Pretend the device was last booted by a version-2 build
    with open(os.path.join(NVM, "item_01.bin"), "wb") as f:
        f.write(struct.pack("<H", 2))
    with StubProc() as proc:
        assert "OLDMODEL" not in model_id(proc)
