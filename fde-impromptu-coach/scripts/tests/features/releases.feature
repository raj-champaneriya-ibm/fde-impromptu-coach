Feature: A tag publishes a release that installs
  Version numbers stopped at v9, the code still said 1.0.0, and the only way to install the coach
  was a clone of main. Now a tag such as v10.0.0 publishes one bundle, on the releases page and in
  GitHub Packages. These scenarios check what .github/workflows/release.yml relies on: the version
  agrees everywhere, the notes leave nothing out, and the bundle installs.

  Scenario: The code and the changelog give the same version
    Given the version in fdecoach/__init__.py
    When the newest version heading in CHANGELOG.md is read
    Then both give the same version

  Scenario: A tag that would publish the wrong release is refused
    Given code and a changelog at version 10.1.0
    When a tag has another version or format, or a change is above the version heading
    Then the check fails and says why
    And the tag v10.1.0 passes

  Scenario: Release notes hold every change since the last version
    Given a changelog with a version heading, two dated changes and an older version
    When the notes for the version are read
    Then they start at its heading and include both dated changes
    And they stop before the older version

  Scenario: The skills link from an unpacked bundle
    Given a bundle built from the last commit
    When it is checked against SHA256SUMS, unpacked and linked with its own link_skills.sh
    Then every skill points into the unpacked folder
