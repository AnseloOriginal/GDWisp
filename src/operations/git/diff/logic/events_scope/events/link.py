import rapidfuzz
from rapidfuzz import fuzz
from src.operations.git.diff.types import LinkEventDiff
from src.operations.project.types import LinkEventData
from src.utils.diff import basic_event_properties_diff

def link_similarity_score(evt_a: LinkEventData, evt_b: LinkEventData):
	return fuzz.ratio(evt_a["target"],evt_b["target"])
	
#Evt_b acts as old while Evt_a as new/source_
def diff_link(evt_a: LinkEventData, evt_b: LinkEventData):
	target = evt_a["target"] if evt_a["target"] == evt_b["target"] else (evt_a["target"],evt_b["target"])
	properties = basic_event_properties_diff(evt_a,evt_b)
	return LinkEventDiff(
		target=target,
		properties=properties,
		type="Link Event"
	)