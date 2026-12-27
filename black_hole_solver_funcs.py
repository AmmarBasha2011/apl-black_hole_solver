"""مولّد تلقائياً — مكتبة black_hole_solver لـ APL.

مكتبة black_hole_solver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية black_hole_solver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLACK_HOLE_SOLVER_FUNCS = {
    "مكتبة_بلاك_هول_سولفير": "black_hole_solver.BlackHoleSolver",
    "مكتبة_بلاك_هول_سولفير_اقرأ_بورد": "black_hole_solver.BlackHoleSolver.read_board",
    "مكتبة_بلاك_هول_سولفير_جديد_بهس_وسير_هاندل": "black_hole_solver.BlackHoleSolver.new_bhs_user_handle",
    "مكتبة_بلاك_هول_سولفير_جلب_التالي_موف": "black_hole_solver.BlackHoleSolver.get_next_move",
    "مكتبة_بلاك_هول_سولفير_جلب_نوم_تيميس": "black_hole_solver.BlackHoleSolver.get_num_times",
    "مكتبة_بلاك_هول_سولفير_جلب_نوم_ستاتيس_ين_كوليكتيون": "black_hole_solver.BlackHoleSolver.get_num_states_in_collection",
    "مكتبة_بلاك_هول_سولفير_حد_يتيراتيونس": "black_hole_solver.BlackHoleSolver.limit_iterations",
    "مكتبة_بلاك_هول_سولفير_ريت_كود_هل_سوسبيند": "black_hole_solver.BlackHoleSolver.ret_code_is_suspend",
    "مكتبة_بلاك_هول_سولفير_ريسوم_سولوتيون": "black_hole_solver.BlackHoleSolver.resume_solution",
    "مكتبة_بلاك_هول_سولفير_ريسيكل": "black_hole_solver.BlackHoleSolver.recycle",
    "مكتبة_بلاك_هول_سولفير_موف": "black_hole_solver.BlackHoleSolverMove",
    "مكتبة_بلاك_هول_سولفير_موف_جلب_كولومن_يدكس": "black_hole_solver.BlackHoleSolverMove.get_column_idx",
    "مكتبة_بلاك_هول_سولفير_ينبوت_كمد_سطر": "black_hole_solver.BlackHoleSolver.input_cmd_line",
}

BLACK_HOLE_SOLVER_CONSTS = {
    "مكتبة_بلاك_هول_سولفير_BHS_BLACK_HOLE_BITS_PER_COL": "black_hole_solver.BlackHoleSolver.BHS__BLACK_HOLE__BITS_PER_COL",
    "مكتبة_بلاك_هول_سولفير_BHS_BLACK_HOLE_MAX_NUM_CARDS_IN_COL": "black_hole_solver.BlackHoleSolver.BHS__BLACK_HOLE__MAX_NUM_CARDS_IN_COL",
    "مكتبة_بلاك_هول_سولفير_BHS_BLACK_HOLE_NUM_كولومنس": "black_hole_solver.BlackHoleSolver.BHS__BLACK_HOLE__NUM_COLUMNS",
    "مكتبة_بلاك_هول_سولفير_BLACK_HOLE_سولفير_END": "black_hole_solver.BlackHoleSolver.BLACK_HOLE_SOLVER__END",
    "مكتبة_بلاك_هول_سولفير_BLACK_HOLE_سولفير_OUT_OF_ITERS": "black_hole_solver.BlackHoleSolver.BLACK_HOLE_SOLVER__OUT_OF_ITERS",
    "مكتبة_بلاك_هول_سولفير_BLACK_HOLE_سولفير_سوكسيس": "black_hole_solver.BlackHoleSolver.BLACK_HOLE_SOLVER__SUCCESS",
}

IMPORT_MODULES = ['black_hole_solver']
IMPORT_CHECK = r"(?<![\w.])(?:black_hole_solver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLACK_HOLE_SOLVER_HELP = [
    "# black_hole_solver - مكتبة black_hole_solver للغة APL",
]

_BLACK_HOLE_SOLVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _black_hole_solver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLACK_HOLE_SOLVER_CONSTS:
        return BLACK_HOLE_SOLVER_CONSTS[word]
    if word in BLACK_HOLE_SOLVER_FUNCS:
        return BLACK_HOLE_SOLVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLACK_HOLE_SOLVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLACK_HOLE_SOLVER_TOKEN.sub(_black_hole_solver_replace, text)
