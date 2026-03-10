import planner
import tools
import memory


def run_agent(task):

    plan = planner.plan_task(task)

    print("Rencana AI:\n",plan)

    if "search" in task:
        result = tools.search_internet(task)

    elif "hitung" in task:
        result = tools.calculator(task.replace("hitung",""))

    else:
        result = "Tugas diproses."

    memory.save(task + " " + result)

    return result