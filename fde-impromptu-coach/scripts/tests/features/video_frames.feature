Feature: Slides and video frames show the marked passage without a stray mark
  A pronunciation or legato video is a row of frames, one for each slide. Pillow draws them. It does not wrap a line
  and does not borrow a missing glyph from another font, so the coach has to do both.

  Scenario: Every line of a passage stays inside the margins
    Given every passage in the library
    When its reading frames are drawn for pronunciation and legato
    Then no word or mark runs past the right margin
    And the last line ends above the credit

  Scenario: The tie and the arrows come from a font that has them
    Given Arial, which has no tie and no arrows
    When the phrase map of a passage is drawn for pronunciation and legato
    Then every tie, arrow and breath mark is drawn in Apple Symbols
    And every word is drawn in Arial

  Scenario: A marked passage ends above the legend
    Given every passage in the library
    When its marked slide is built for pronunciation and legato
    Then the passage with its ties and breath marks ends above the legend

  Scenario: A mark stays with its word
    Given every passage in the library
    When its phrase map is drawn for pronunciation and legato
    Then no line starts with a tie, an arrow or a breath mark
    And on the slides a no-break space joins every breath mark to the text before it
