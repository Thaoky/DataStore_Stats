from pathlib import Path
import unittest
from lupa.lua51 import LuaRuntime
class InventoryUnitTests(unittest.TestCase):
 def test_player_inventory_change_scans_current_character(self):
  l=self.runtime();l.execute("handler('UNIT_INVENTORY_CHANGED','player');assert(scans==1)")
 def test_other_units_and_missing_unit_never_scan_current_character(self):
  l=self.runtime();l.execute("for _,u in ipairs({'target','party1','raid1','pet','playerpet',''})do handler('UNIT_INVENTORY_CHANGED',u)end;handler('UNIT_INVENTORY_CHANGED');assert(scans==0)")
 def runtime(self):
  s=(Path(__file__).resolve().parents[1]/'DataStore_Stats/DataStore_Stats.lua').read_text('utf-8-sig');a=s.index('addon:ListenTo("UNIT_INVENTORY_CHANGED"');b=s.index('\n\taddon:ListenTo(',a);l=LuaRuntime();l.execute("scans=0;function ScanStats()scans=scans+1 end;addon={ListenTo=function(_,event,f)assert(event=='UNIT_INVENTORY_CHANGED');handler=f end}");l.execute(s[a:b]);return l
if __name__=='__main__':unittest.main()
