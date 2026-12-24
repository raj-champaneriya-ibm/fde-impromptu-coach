Feature: QuickTime Player records audio for both audio practices
  Pronunciation and legato use the microphone selected in QuickTime Player.
  FFmpeg can build a video after the session, but it never records the microphone.

  Scenario: Both audio practices record without FFmpeg
    Given the default settings and no FFmpeg tools on the path
    When pronunciation and legato record their audio
    Then QuickTime saves an M4A file for each practice

  Scenario: Old recorder settings cannot restore FFmpeg capture
    Given a config file with the old recorder and microphone settings
    When legato records and an unrelated setting is saved
    Then QuickTime records and the saved config no longer lists the old settings

  Scenario: The recorder option cannot be set again
    Given QuickTime is the only supported recorder
    When the learner tries to set the old recorder option
    Then the CLI rejects it and explains where to select the microphone

  Scenario: A failed QuickTime start leaves the practice unrecorded
    Given QuickTime cannot start an audio recording
    When the learner starts a pronunciation session and declines to retry
    Then the coach reports the QuickTime error without playing the deck or marking the practice recorded

  Scenario: A failed QuickTime save leaves the app open
    Given QuickTime starts recording but cannot save the take
    When a pronunciation session ends
    Then the coach reports the save failure and leaves QuickTime open so the learner can save the take

  Scenario: The last failed take does not offer Try again
    Given QuickTime cannot start a recording
    When the learner picks Try again after a failed impromptu or audio session
    Then the first message offers Try again
    And the message after the second take offers only what the coach will do
