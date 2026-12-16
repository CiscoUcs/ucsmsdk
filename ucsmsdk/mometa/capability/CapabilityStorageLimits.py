"""This module contains the general information for CapabilityStorageLimits ManagedObject."""

from ...ucsmo import ManagedObject
from ...ucscoremeta import MoPropertyMeta, MoMeta
from ...ucsmeta import VersionMeta


class CapabilityStorageLimitsConsts:
    pass


class CapabilityStorageLimits(ManagedObject):
    """This is CapabilityStorageLimits class."""

    consts = CapabilityStorageLimitsConsts()
    naming_props = set([])

    mo_meta = MoMeta("CapabilityStorageLimits", "capabilityStorageLimits", "storage-limits", VersionMeta.Version211a, "InputOutput", 0x1f, [], ["read-only"], ['topSysDefaults'], ['capabilityFeatureLimits'], [None])

    prop_meta = {
        "child_action": MoPropertyMeta("child_action", "childAction", "string", VersionMeta.Version211a, MoPropertyMeta.INTERNAL, 0x2, None, None, r"""((deleteAll|ignore|deleteNonPresent),){0,2}(deleteAll|ignore|deleteNonPresent){0,1}""", [], []),
        "dn": MoPropertyMeta("dn", "dn", "string", VersionMeta.Version211a, MoPropertyMeta.READ_ONLY, 0x4, 0, 256, None, [], []),
        "rn": MoPropertyMeta("rn", "rn", "string", VersionMeta.Version211a, MoPropertyMeta.READ_ONLY, 0x8, 0, 256, None, [], []),
        "sacl": MoPropertyMeta("sacl", "sacl", "string", VersionMeta.Version302c, MoPropertyMeta.READ_ONLY, None, None, None, r"""((none|del|mod|addchild|cascade),){0,4}(none|del|mod|addchild|cascade){0,1}""", [], []),
        "ssd_life_left_critical_threshold": MoPropertyMeta("ssd_life_left_critical_threshold", "ssdLifeLeftCriticalThreshold", "uint", VersionMeta.Version603a, MoPropertyMeta.READ_ONLY, None, None, None, None, [], ["0-100"]),
        "ssd_life_left_moderate_threshold": MoPropertyMeta("ssd_life_left_moderate_threshold", "ssdLifeLeftModerateThreshold", "uint", VersionMeta.Version603a, MoPropertyMeta.READ_ONLY, None, None, None, None, [], ["0-100"]),
        "status": MoPropertyMeta("status", "status", "string", VersionMeta.Version211a, MoPropertyMeta.READ_WRITE, 0x10, None, None, r"""((removed|created|modified|deleted),){0,3}(removed|created|modified|deleted){0,1}""", [], []),
    }

    prop_map = {
        "childAction": "child_action", 
        "dn": "dn", 
        "rn": "rn", 
        "sacl": "sacl", 
        "ssdLifeLeftCriticalThreshold": "ssd_life_left_critical_threshold", 
        "ssdLifeLeftModerateThreshold": "ssd_life_left_moderate_threshold", 
        "status": "status", 
    }

    def __init__(self, parent_mo_or_dn, **kwargs):
        self._dirty_mask = 0
        self.child_action = None
        self.sacl = None
        self.ssd_life_left_critical_threshold = None
        self.ssd_life_left_moderate_threshold = None
        self.status = None

        ManagedObject.__init__(self, "CapabilityStorageLimits", parent_mo_or_dn, **kwargs)
