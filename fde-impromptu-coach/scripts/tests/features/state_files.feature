Feature: A failed read never costs the learner their history
  The JSON files in ~/FDE-Impromptu/state hold every session and every streak. A read can fail for a
  moment, for example while another program saves the file. One failed read used to count as damage:
  the coach renamed the file and started an empty history without telling anyone. Now it reads up to
  four times. It moves a file aside only when the last two reads gave the same broken content.

  Scenario: A read that fails once is tried again
    Given a history with a recorded day, and a disk that fails the first read
    When the coach opens the history
    Then the recorded day is there
    And the file has not changed

  Scenario: A half-written file is read again
    Given a history that another program has half written
    When the coach opens the history and the rest arrives after the first read
    Then the recorded day is there
    And no file was set aside

  Scenario: A file that keeps changing is not called damaged
    Given a history that another program is still writing after the last read
    When the coach opens the history
    Then the coach stops and says that it could not read the file
    And no file was set aside

  Scenario: An unreadable file stops the command and stays where it is
    Given a history that the coach cannot read
    When a command needs it
    Then the command fails and names the file and the reason
    And the learner gets a notification
    And nothing was renamed or created in its place

  Scenario: A damaged file is set aside and the learner is told
    Given a history that is not valid JSON
    When a command opens it
    Then the damaged file is kept, byte for byte, under a new name with the time
    And the learner gets a notification with that name
    And the command goes on with a new history

  Scenario: A second damaged file does not replace the first
    Given two damaged histories in the same second
    When the coach opens the history each time
    Then both damaged files are kept

  Scenario: Doctor lists the state files that need attention
    Given a damaged history that was set aside, and a legato history that the coach cannot read
    When fde-coach doctor runs
    Then it names both files

  Scenario: An unreadable passage library is never overwritten
    Given imported passages in a file that is not valid JSON
    When the learner imports another book
    Then the command fails and the file has not changed
    And the practices still have the built-in passages

  Scenario: A typing mistake in the settings names the line
    Given a config.json with a missing comma
    When the learner changes a setting
    Then the command names the file and the line
    And the file has not changed

  Scenario: Learning progress with merge markers stays in the repo
    Given a progress.json with Git merge markers
    When fde-coach learn status runs
    Then the command names the file and the line
    And the file has not changed
