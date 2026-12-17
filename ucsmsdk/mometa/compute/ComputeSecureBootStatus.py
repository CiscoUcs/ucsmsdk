"""This module contains the general information for ComputeSecureBootStatus ManagedObject."""

from ...ucsmo import ManagedObject
from ...ucscoremeta import MoPropertyMeta, MoMeta
from ...ucsmeta import VersionMeta


class ComputeSecureBootStatusConsts:
    pass


class ComputeSecureBootStatus(ManagedObject):
    """This is ComputeSecureBootStatus class."""

    consts = ComputeSecureBootStatusConsts()
    naming_props = set([])

    mo_meta = MoMeta("ComputeSecureBootStatus", "computeSecureBootStatus", "secure-boot-status", VersionMeta.Version603a, "InputOutput", 0x1f, [], ["read-only"], ['computeBlade', 'computeRackUnit', 'computeServerUnit'], ['faultInst'], [None])

    prop_meta = {
        "child_action": MoPropertyMeta("child_action", "childAction", "string", VersionMeta.Version603a, MoPropertyMeta.INTERNAL, 0x2, None, None, r"""((deleteAll|ignore|deleteNonPresent),){0,2}(deleteAll|ignore|deleteNonPresent){0,1}""", [], []),
        "dn": MoPropertyMeta("dn", "dn", "string", VersionMeta.Version603a, MoPropertyMeta.READ_ONLY, 0x4, 0, 256, None, [], []),
        "flt_aggr": MoPropertyMeta("flt_aggr", "fltAggr", "ulong", VersionMeta.Version603a, MoPropertyMeta.INTERNAL, None, None, None, None, [], []),
        "health": MoPropertyMeta("health", "health", "string", VersionMeta.Version603a, MoPropertyMeta.READ_ONLY, None, 0, 510, None, [], []),
        "message": MoPropertyMeta("message", "message", "string", VersionMeta.Version603a, MoPropertyMeta.READ_ONLY, None, 0, 510, None, [], []),
        "rn": MoPropertyMeta("rn", "rn", "string", VersionMeta.Version603a, MoPropertyMeta.READ_ONLY, 0x8, 0, 256, None, [], []),
        "sacl": MoPropertyMeta("sacl", "sacl", "string", VersionMeta.Version603a, MoPropertyMeta.READ_ONLY, None, None, None, r"""((none|del|mod|addchild|cascade),){0,4}(none|del|mod|addchild|cascade){0,1}""", [], []),
        "status": MoPropertyMeta("status", "status", "string", VersionMeta.Version603a, MoPropertyMeta.READ_WRITE, 0x10, None, None, r"""((removed|created|modified|deleted),){0,3}(removed|created|modified|deleted){0,1}""", [], []),
    }

    prop_map = {
        "childAction": "child_action", 
        "dn": "dn", 
        "fltAggr": "flt_aggr", 
        "health": "health", 
        "message": "message", 
        "rn": "rn", 
        "sacl": "sacl", 
        "status": "status", 
    }

    def __init__(self, parent_mo_or_dn, **kwargs):
        self._dirty_mask = 0
        self.child_action = None
        self.flt_aggr = None
        self.health = None
        self.message = None
        self.sacl = None
        self.status = None

        ManagedObject.__init__(self, "ComputeSecureBootStatus", parent_mo_or_dn, **kwargs)
