from src.operations.git.diff.logic.per_type import old_new_diff
from src.operations.git.diff.logic.events_scope.events.shared import general_event_similarity_score
from src.operations.git.diff.logic.events_scope.events.instructions import diff_instructions
from src.operations.git.diff.types import ForEachEventDiff
from src.operations.project.types import ForEachEventData
from src.utils.diff import basic_event_properties_diff, context_aware_variable_diff
from src.utils.similarity import adjust_multiple_scores, property_diff_score

special_keys = ["object","loopIndexVariable","orderBy","order","limit"]
def foreach_event_similarity_score(evtA: ForEachEventData, evtB: ForEachEventData):
	return adjust_multiple_scores([
		(general_event_similarity_score(evtA,evtB),75),
		(property_diff_score(special_keys,evtA,evtB),25)
	])

def foreach_event_properties_diff(evtA: ForEachEventData, evtB: ForEachEventData):
    return old_new_diff(
        special_keys,
        evtA, evtB,
        alt_names={
        	"loopIndexVariable": "Loop Index Variable", 
        	"object": "Object",
        	"orderBy": "Order By",
        	"order": "Order",
        	"limit": "Limit"
        }
    )

def foreach_diff(evtA: ForEachEventData, evtB: ForEachEventData):
	actions = diff_instructions(evtA["actions"],evtB["actions"])
	conditions = diff_instructions(evtA["conditions"],evtB["conditions"])
	variables = context_aware_variable_diff(evtA.get("variables"),evtB.get("variables"))
	properties = basic_event_properties_diff(evtA,evtB)
	special_properties = foreach_event_properties_diff(evtA,evtB)

	return ForEachEventDiff(
		actions=actions,
		conditions=conditions,
		type="Foreach Event",
		variables=variables,
		properties=properties,
		special_properties=special_properties,
	)
