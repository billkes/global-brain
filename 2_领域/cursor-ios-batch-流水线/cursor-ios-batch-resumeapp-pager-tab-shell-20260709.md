# ResumeApp: horizontal pager satisfies 3-tab tool contract

**Context:** ResumeApp Phase 1 PM/UI plan (2026-07-09). Designer deck drew `navigationPattern = Horizontal pager with dot indicator`; tool contract requires exactly 3 functional tabs.

**Pattern:** Use `PageView` (3 pages: Forge / Archive / Profile) + `navigation/page_indicator` dot bar as **main shell** (S03) instead of `BottomNavigationBar`. Swipe and dot tap switch areas. Tab labels under dots use `labelSmall`.

**Why it works:** Satisfies designer deck dominant navigation without violating tool app 3-area rule. Dot bar replaces traditional tab bar visually—audit should check page count = 3 and registry `tab1Name`/`tab2Name`/`tab3Name` match pager pages.

**Pitfall:** Do not add a second bottom `TabBar` on top of the pager—duplicate navigation reads as template churn and wastes safe-area space on 375pt.

**Registry:** `tab1Name`/`tab2Name`/`tab3Name` still required in `本包登记信息.json` even when UI is pager-driven.


## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]