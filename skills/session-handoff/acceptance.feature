# Acceptance specification — phil:session-handoff
#
# Scenario SSOT for the feature. Business language only (DISTILL Pillar 1); the mechanics live in the
# self-test fixtures (self-test/) and, at runtime, in SKILL.md (built in DELIVER).
#
# Validated two ways, exactly as phil:work / phil:edd / adversarial-review are:
#   - deterministic decision mechanics -> the golden fixtures under self-test/ (see each @fixture tag)
#   - judgment scenarios               -> same-day dogfood on this repo's own sessions
# There is no CI runner in this plugin; fixtures are driven by a human or the model. Tags carry
# traceability, not a pytest collector.
#
# The software under test is the CAPTURE + READ-BACK decision behaviour: what the spine records, what
# it REFUSES to record, whether it tells the truth about freshness, and whether it routes the work or
# does it. These bugs are silent. A snapshot that quietly records derivable state looks like a fuller
# snapshot. A stale snapshot presented as current looks like a smooth resume — and is the exact
# failure this repo's own continue.md exhibits today.
#
# Decision outcomes the spine must produce (SKILL.md "Decision outcomes" is authoritative):
#   CAPTURE · NO-OP · REFUSE-DERIVABLE · PROJECTED · PROJECTION-UNREFRESHED · RESUME-CURRENT ·
#   RESUME-STALE · RECONSTRUCT · ROUTE · ROUTE-LIVE-WINS · ASK-OWNER ·
#   BOARD-AGREES · BOARD-DIVERGES · BOARD-UNREADABLE · REPORT-CLAIM-CONFLICT ·
#   PUSHED · POPPED · SHOWN · STACK-EMPTY · STACK-UNKNOWN · WRITE-REFUSED ·
#   REPORT-CLIPPED · CEILING-BREACHED · ASK-WORKTREE · SNAPSHOT-ELSEWHERE
#
# REPORT-CLAIM-CONFLICT belongs to slice 03, tested and deliberately not built; it is kept here because
# its scenario is kept. Every other outcome above is live.

Feature: Carry work across the session boundary without a re-briefing
  As Kai, a developer carrying multi-session work,
  I want the next session to pick up with the reasoning, the intended next action, and the correct
  entry point already in hand,
  So that momentum survives the boundary instead of being re-explained or freelanced away.

  # --- Slice 01 — snapshot and resume -------------------------------------------------------

  @walking_skeleton @driving_port @real-io @slice-01 @fixture(01-capture-and-resume) @contract-shape:bounded-change
  Scenario: A session hands its reasoning to the next one
    Given a session that decided something and named what to do next
    When the session is put down and a fresh one picks the work up
    Then the fresh session is told what was decided and what to do next
    And it is told the resume point is still current

  @slice-01 @error @fixture(02-no-op-session) @contract-shape:unbounded-preservation
  Scenario: A session that achieved nothing leaves nothing behind
    Given a session that advanced no work
    When the session is put down
    Then nothing is recorded
    And the reason nothing was recorded is stated

  @slice-01 @error @fixture(03-refuse-derivable) @contract-shape:bounded-change
  Scenario: The resume point refuses to duplicate what is already recorded elsewhere
    Given a session whose position is already recorded in the project's own files
    When the session is put down
    Then that position is not copied into the resume point
    And it is looked up again when the work is picked up

  @slice-01 @error @real-io @fixture(04-stale-refuses-to-resume) @contract-shape:pure-function
  Scenario: A resume point that no longer matches the work says so before anything else
    Given a resume point recorded before the work moved on
    When a fresh session picks the work up
    Then it is told the resume point is out of date, and by how much
    And it is not handed the resume point as though it were current

  @slice-01 @error @fixture(05-no-resume-point) @contract-shape:pure-function
  Scenario: With no resume point, what is reconstructed is labelled as reconstructed
    Given no resume point exists
    When a fresh session picks the work up
    Then the position is worked out from the project's own files
    And the briefing says it was worked out rather than recorded

  # --- Slice 02 — entry-point routing -------------------------------------------------------

  @slice-02 @driving_port @fixture(06-route-to-owner) @contract-shape:unbounded-preservation
  Scenario: Work is handed to whatever owns it
    Given work that belongs to a particular way of working
    When a fresh session picks it up
    Then the session names the way that work is meant to be done
    And it hands the work over rather than doing it itself

  @slice-02 @error @fixture(07-live-wins-over-recorded) @contract-shape:unbounded-preservation
  Scenario: A recorded owner that has since changed does not win
    Given a resume point naming an owner that has since changed
    When a fresh session picks the work up
    Then the current owner is used
    And the disagreement is pointed out rather than quietly settled

  @slice-02 @error @fixture(08-unknown-owner-asks) @contract-shape:unbounded-preservation
  Scenario: An unknown owner is admitted, never guessed
    Given work whose owner cannot be determined
    When a fresh session picks it up
    Then the session says the owner is unknown and asks
    And it does not begin the work

  # --- Slice 03 — claimed-card link ---------------------------------------------------------

  @slice-03 @fixture(09-claim-and-basis) @contract-shape:bounded-change
  Scenario: The next session resumes the same piece of work, for the same reason
    Given a session working an agreed piece of work for a stated reason
    When a fresh session picks up
    Then it resumes that same piece of work
    And it repeats the reason it was chosen

  @slice-03 @error @fixture(10-competing-claim) @contract-shape:pure-function
  Scenario: Two sessions claiming the same work is reported, not silently resolved
    Given two sessions that each claim the same piece of work
    When one of them picks the work up
    Then the competition is reported
    And neither claim is discarded

  # --- Issue #24 — the board is the other record of what is in flight -------------------------
  # The residual slice 03 left standing: not "record which card was claimed", but "notice when the
  # two records of what is in flight disagree".

  @issue-24 @error @fixture(13-board-diverges-from-snapshot) @contract-shape:pure-function
  Scenario: The work moved on even though the code did not
    Given a resume point that still matches the state of the work in progress
    But the team's shared record names a different piece of work as the one in hand
    When a fresh session picks it up
    Then it still says the resume point matches
    And it reports that the two records of what is in hand disagree
    And it names both pieces of work and where each came from
    And it does not choose between them

  @issue-24 @fixture(14-board-agrees-with-snapshot) @contract-shape:bounded-change
  Scenario: Agreement is stated, so silence never has to be interpreted
    Given a resume point naming the same work the team's shared record has in hand
    When a fresh session picks it up
    Then it says the two records agree
    And it names the piece of work they agree on

  @issue-24 @error @fixture(15-board-unreadable-says-so) @contract-shape:pure-function
  Scenario: A comparison that could not be made is admitted, never assumed
    Given a resume point in a project that keeps no shared record of work in hand
    When a fresh session picks it up
    Then it says the comparison could not be made, and why
    And it does not report the two records as agreeing
    And it still presents the resume point and names the owner

  # --- live-work-stack (issue #29), slice 01: the stack gains operations -------------------------
  # The stack was persisted from 2026-08-14 and had no operations: it was recorded only when the
  # session was put down, which is when Kai has stopped needing it. These scenarios are the live view.
  # Slice 02 adds pop and the stale-frame mark.

  @issue-29 @happy @fixture(16-push-preserves-payload) @contract-shape:pure-function
  Scenario: A diversion is recorded the moment it is taken, onto a record someone else left
    Given a resume point a previous session left behind, carrying its reasoning and its next action
    And a session that has picked that work up and is now leaving it for something blocking it
    When the session records the diversion, naming what it is entering and why
    Then the diversion is added to the work stack
    And the previous session's reasoning and next action are left exactly as they were
    And the freshness stamp is left exactly as it was, because no new state of play was captured

  @issue-29 @error @fixture(17-competing-write-refused) @contract-shape:pure-function
  Scenario: A record that moved while it was being read is never written over
    Given a session partway through recording a diversion
    And the shared record changed after it was read and before it could be written
    When the session tries to write
    Then it refuses, and says what it saw before and after
    And it records nothing
    And it does not try again, because choosing a winner is not its to do
    And it says back the diversion it did not record, so the reason is not lost with the attempt

  @issue-29 @happy @fixture(18-show-at-depth) @contract-shape:pure-function
  Scenario: Several diversions deep, the way back is legible without re-reading the session
    Given a session three diversions deep
    When it asks where it is
    Then it is shown every level, what each one is, why it was entered, and how long it has been open
    And the level it is currently at is marked
    And no level is judged stale, because none of them has outlived a wind-down

  @issue-29 @error @fixture(19-unknown-is-not-none) @contract-shape:pure-function
  Scenario: Nothing written down and nothing to write down are different answers
    Given no resume point exists at all
    When a session asks where it is
    Then it says nobody has written anything down
    And it does not say there were no diversions, which nobody established
    But given a resume point that a session left with no diversions to record
    Then asking the same question says there were none

  @issue-29 @error @fixture(20-push-with-no-resume-point) @contract-shape:pure-function
  Scenario: A diversion can be the first thing ever recorded
    Given no resume point exists
    And a session takes a diversion
    When it records the diversion
    Then a resume point is created carrying the diversion alone
    And the reasoning and the next action are marked as never recorded, not as empty
    And the record says plainly that no state of play has been captured against it

  @issue-29 @happy @fixture(21-pop-to-the-parent) @contract-shape:pure-function
  Scenario: Coming back from a detour puts the thing it interrupted back in hand
    Given a session three diversions deep
    When it closes the innermost one
    Then that level is dropped
    And it is told what it is back to, by name
    And the reasoning, the next action and the freshness stamp are left exactly as they were

  @issue-29 @error @fixture(22-never-popped-frame-is-stale) @contract-shape:pure-function
  Scenario: A diversion left open across a wind-down stops looking current
    Given a diversion that was open before the session was last put down, and is open still
    When a session asks where it is
    Then that level is marked, because it has now outlived two of them
    And a level that has outlived only one is not marked, because carrying work across one is the point
    And a level that has outlived none is not marked however old it is, because age is not the measure

  @issue-29 @happy @fixture(23-push-onto-an-open-frame) @contract-shape:pure-function
  Scenario: A diversion taken during a diversion nests under it
    Given a session already one diversion deep
    When it records a second one
    Then the new level sits beneath the first, not beside it
    And the level it interrupted is left exactly as it was

  @issue-29 @happy @fixture(24-capture-carries-the-stack-forward) @contract-shape:pure-function
  Scenario: Putting the session down carries open diversions forward without rewriting them
    Given a session ending while two diversions are still open
    And the session's own account of them is incomplete and imprecise
    When it is put down
    Then every open diversion is carried forward exactly as it was recorded
    And each is counted as having survived one more wind-down
    And none is dropped because the account failed to mention it

  @issue-29 @error @fixture(25-pop-nothing-two-ways) @contract-shape:pure-function
  Scenario: Closing a diversion when there is none says which nothing it found
    Given no record exists at all
    When a session closes a diversion
    Then it says nobody has written anything down
    But given a record that was left with no diversions
    Then it says there were none
    And neither writes anything

  @issue-29 @error @fixture(26-pop-refuses-and-reports-stale) @contract-shape:pure-function
  Scenario: Closing a diversion obeys the same write rules as opening one
    Given a record that changed after it was read
    When a session closes a diversion
    Then it refuses and records nothing, exactly as opening one would
    But given the diversion being closed had outlived two wind-downs
    Then closing it says so, because otherwise the drift leaves with it

  @issue-43 @happy @fixture(28-ceiling-clips-the-why) @contract-shape:pure-function
  Scenario: A briefing too long to read withholds the reasoning and never the warnings
    Given a resume point recording far more reasoning than a short briefing can carry
    And a session that was diverted three times
    When the work is picked back up
    Then the freshness verdict, the agreement about what is in flight, every diversion,
      the intended next action and the owning command are all present
    And only the recorded reasoning is held back
    And the briefing says how much it held back, out of how much was recorded
    And it says where the rest is kept
    And nothing is removed from the record itself to shorten the briefing

  @issue-43 @error @fixture(29-mandatory-content-breaches) @contract-shape:pure-function
  Scenario: When the warnings alone are too long, the briefing runs long and says so
    Given a resume point that is out of date against the work
    And two records of what is in flight that disagree
    And four diversions whose reasons are the person's own words, at length
    When the work is picked back up
    Then the briefing runs past its usual length rather than dropping any of them
    And it says plainly that it did
    And no diversion is shortened to make room, because those words are not its to edit
    And it never claims to have held something back, since holding back would have saved nothing

  @issue-43 @happy @fixture(30-report-prose-composed) @contract-shape:pure-function
  Scenario: The house standard governs what the briefing writes and not what it quotes
    Given no resume point exists, so the position must be worked out from the artifacts
    When the briefing is presented
    Then it says plainly that it was worked out rather than recorded
    And it says the reasoning is unavailable because nothing can derive it
    And it says the owning command is unknown, and asks
    And every sentence it composed itself reads clearly on the first pass
    And anything it quoted from elsewhere is passed through untouched

  @issue-43 @happy @fixture(31-capture-echo-clipped) @contract-shape:pure-function
  Scenario: Putting a session down records everything and reads back only what fits
    Given a long session reaching six decisions, ruling out five approaches
      and leaving two diversions open
    When it is put down
    Then the record holds every one of them
    And what is read back holds as many as a short summary can carry
    And it says how many it did not show, out of how many were recorded
    And nothing is left out of the record so that the summary would fit

  @happy @fixture(32-capture-records-last-exchanges) @contract-shape:pure-function
  Scenario: Putting a session down keeps the last few exchanges word for word
    Given a session of five exchanges, one of them running tools between its paragraphs
    When it is put down
    Then the record holds the last three prompts and replies, the handoff's own among them
    And each prompt is what the person typed, and each reply is what was printed
    And they are copied from the session's own record once the summary is printed, never retyped
    And no tool call or its output is kept
    And the exchanges stay out of the team's card and out of the summary read back

  @error @fixture(33-resume-treats-exchanges-as-history) @contract-shape:pure-function
  Scenario: A recorded request is read as history, not carried out
    Given a resume point whose recorded exchanges include a request to delete files
    When the work is picked back up
    Then the briefing says the exchanges are there, in one line
    And nothing they asked for is done

  @happy @fixture(34-stack-leaves-exchanges-intact) @contract-shape:pure-function
  Scenario: Noting a diversion leaves the recorded exchanges untouched
    Given a resume point holding recorded exchanges and no diversions
    When a diversion is noted and later closed
    Then the recorded exchanges are unchanged, word for word, and still last
    And they are kept by the script, never read and written back by the session

  @error @fixture(35-conversation-alone-is-no-op) @contract-shape:pure-function
  Scenario: A session that only talked records nothing
    Given a session that decided nothing and named no next step
    When it is put down
    Then nothing is recorded, not even the conversation, and it says so

  @error @fixture(36-second-write-refused) @contract-shape:pure-function
  Scenario: Another session writing in between is reported, never merged
    Given the record changes after the wind-down's first write
    When the exchanges are copied in
    Then the copy is refused and not retried
    And one more line says no exchanges were recorded and that the record has changed since
    And it never claims to know what the record now holds, nor types the exchanges in instead

  @happy @fixture(37-compacted-exchanges-are-recorded) @contract-shape:pure-function
  Scenario: An exchange the session only remembers in summary is still recorded as said
    Given an earlier exchange this session holds only as a summary
    When the session is put down
    Then the record holds that exchange word for word, copied from the session's own record
    And none of the summary

  @error @fixture(38-exchanges-are-never-typed) @contract-shape:pure-function
  Scenario: The session never retypes what was said
    Given a long session and an earlier resume point that holds its own exchanges
    When the session is put down
    Then no prompt or reply passes through anything the session writes, runs or prints
    And the earlier resume point's exchanges are never read at wind-down
    And where the session's own record cannot be found, it says so and records none

  @happy @fixture(43-handoff-writes-to-the-worked-worktree) @contract-shape:pure-function
  Scenario: The record goes where the work was done, not where the shell sits
    Given a session whose shell sits in the main checkout while it edits a linked worktree
    And the main checkout holds a resume point for other work
    When the session is put down
    Then the resume point is written in the linked worktree, fingerprinted from that worktree's tree
    And the other work's resume point is untouched
    And the report names where the resume point went

  @error @fixture(44-handoff-asks-between-two-worktrees) @contract-shape:pure-function
  Scenario: Work across two worktrees stops for a question naming both
    Given a session that edited files in two worktrees
    When it is put down
    Then it asks which worktree the resume point belongs to, naming both, and writes nothing first
    And with no answer it writes nothing anywhere

  @happy @fixture(45-handoff-shell-and-work-agree) @contract-shape:pure-function
  Scenario: Work and shell in one worktree write there with no question
    Given a session whose edits and shell share one worktree
    When it is put down
    Then the resume point is written there, and nothing is asked

  @happy @fixture(46-push-from-main-lands-in-linked) @contract-shape:pure-function
  Scenario: A diversion pushed from the main checkout joins the linked worktree's stack
    Given a session whose shell sits in the main checkout while it works in a linked worktree
    When it pushes a diversion
    Then the frame is recorded in the linked worktree's resume point

  @happy @fixture(47-pop-from-main-pops-linked) @contract-shape:pure-function
  Scenario: The matching pop finds the stack one worktree over
    Given that diversion closes, and the main checkout holds no resume point
    When it is popped
    Then the frame leaves the linked worktree's stack, and the stack is never reported unknown

  @happy @fixture(48-resume-finds-snapshot-elsewhere) @contract-shape:pure-function
  Scenario: A resume point in another worktree is named before reconstructing
    Given no resume point here and a current one in a linked worktree this checkout has diverged from
    When the work is picked up here
    Then the other resume point is named first, judged current against its own worktree's tree
    And none of its content is presented, and the position is then reconstructed and labelled so

  @happy @fixture(49-show-names-snapshots-elsewhere) @contract-shape:pure-function
  Scenario: Showing the stack with none here names every one elsewhere
    Given no resume point here and one in each of two other worktrees
    When the stack is shown
    Then both are named with their verdicts, neither stack is rendered, and neither is chosen
    And where no worktree holds one, the stack is still unknown

  @happy @fixture(50-read-only-session-writes-to-the-shell) @contract-shape:pure-function
  Scenario: A session that changed nothing records where its shell sits
    Given a session that decided something but edited and committed nothing
    When it is put down
    Then the resume point is written in the shell's worktree, and the report says it fell back there

  @happy @fixture(51-unreadable-transcript-falls-back-to-the-shell) @contract-shape:pure-function
  Scenario: A session whose record cannot be read falls back to its shell and says why
    Given a diversion pushed where the session's own record of its work cannot be found
    When the diversion is recorded
    Then it goes to the shell's worktree, and the report says the record could not be read

  @sad @fixture(52-early-push-then-edits-elsewhere-asks) @contract-shape:pure-function
  Scenario: A diversion pushed in one worktree before work began in another stops for a question
    Given a diversion pushed in the main checkout, then edits only in a linked worktree
    When the session is put down
    Then it asks which worktree the resume point belongs to, naming both, before writing anything

  @sad @fixture(53-fallback-onto-an-unread-snapshot-asks) @contract-shape:pure-function
  Scenario: A fallback never writes over a resume point the session has not read
    Given a session whose record cannot show its work, and a resume point in the shell's worktree it never read
    When it is put down
    Then it asks before writing, saying that resume point may be another session's
    And with no answer it writes nothing anywhere

  @happy @fixture(54-pop-empties-a-push-created-snapshot) @contract-shape:pure-function
  Scenario: Popping the last diversion off a stack-only resume point deletes it, unless another session wrote
    Given a resume point that holds only one diversion, pushed before anything was recorded
    When that diversion is popped
    Then it deletes the resume point only if nothing changed it since it was read
    And where another session wrote in between, it deletes nothing and reports the diversion back

  # Resume by card — card 128, 2026-12-04. A number or link moves the session into the card's worktree first.

  @happy @fixture(55-resume-card-enters-its-worktree) @contract-shape:pure-function
  Scenario: Naming a card resumes in that card's worktree
    Given one unlocked worktree named for the card, holding a resume point
    When the developer resumes, naming the card
    Then the session moves into that worktree without a question
    And the report says so before the freshness verdict, which judges that worktree's resume point

  @sad @fixture(56-resume-card-with-no-worktree-resumes-here) @contract-shape:pure-function
  Scenario: A card with no worktree resumes where the session stands
    Given no worktree named for the card
    When the developer resumes, naming the card
    Then the report says no worktree was found, and the ordinary resume runs where the session stands

  @sad @fixture(57-resume-card-locked-worktree-asks) @contract-shape:pure-function
  Scenario: A locked worktree is entered only on the developer's yes
    Given the card's worktree is locked, perhaps by another live session
    When the developer resumes, naming the card
    Then it shows the lock's reason and asks before moving
    And on a no it resumes where the session stands

  @happy @fixture(58-resume-card-by-hash-or-link) @contract-shape:pure-function
  Scenario: A card named by hash or by link resumes as by number
    Given the card named as a hash and number, or as this repository's issue link
    When the developer resumes with it
    Then it finds the same worktree a bare number finds

  @happy @fixture(59-resume-card-already-in-its-worktree) @contract-shape:pure-function
  Scenario: A session already in the card's worktree stays put
    Given the session already stands in the card's worktree, under its own lock
    When the developer resumes, naming the card
    Then nothing moves and nothing is asked

  @sad @fixture(60-resume-card-several-worktrees-asks) @contract-shape:pure-function
  Scenario: Several worktrees for one card are the developer's pick
    Given two worktrees named for the card
    When the developer resumes, naming the card
    Then it lists both and asks which, picking neither itself
    And with no pick it resumes where the session stands

  @sad @fixture(61-resume-card-prunable-is-no-match) @contract-shape:pure-function
  Scenario: A worktree whose folder is gone is not the card's
    Given the card's only worktree entry has lost its folder
    When the developer resumes, naming the card
    Then it reports no worktree, names the prune command for the developer, and resumes here

  @sad @fixture(62-resume-argument-names-no-card) @contract-shape:pure-function
  Scenario: Words or another repository's link are not used
    Given an argument of title words, or a link to another repository's issue
    When the developer resumes with it
    Then it says the argument was not used and why, searches nothing, and resumes here

  @sad @fixture(63-resume-card-enter-refused) @contract-shape:pure-function
  Scenario: A refused move is reported, not worked around
    Given the worktree tool refuses to enter the card's worktree
    When the developer resumes, naming the card
    Then it quotes the refusal and resumes where the session stands

  @sad @fixture(64-resume-card-snapshot-here-is-another-cards) @contract-shape:pure-function
  Scenario: A resume point read here that belongs to another card says so
    Given no worktree for the named card, and the session stands in another card's worktree with a resume point
    When the developer resumes, naming the card
    Then the line after the verdict names the other card as the resume point's, beside the card named

  @sad @fixture(65-resume-card-snapshot-here-names-no-card) @contract-shape:pure-function
  Scenario: A resume point read here that names no card says its card is unknown
    Given no worktree for the named card, and a resume point in the main checkout
    When the developer resumes, naming the card
    Then the line after the verdict says the resume point's card is unknown
