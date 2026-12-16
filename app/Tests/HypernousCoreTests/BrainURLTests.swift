import Foundation
import Testing
import HypernousCore

@Test(arguments: ["", "local-brain", "http://localhost:8765/v1/session", "ws:/v1/session", "ws://localhost:99999",
                  "ws://brain.example/v1/session", "ws://192.168.1.5:8765",
                  "wss://person:token@example.com", "ws://localhost.example"])
func brainURLRejectsInvalidWebSockets(_ value: String) {
    #expect(BrainLaunch.sessionURL(value) == nil)
}

@Test(arguments: ["ws://127.0.0.1:8765/v1/session", "wss://brain.example/v1/session",
                  "ws://localhost:8765", "ws://[::1]:8765"])
func brainURLAcceptsLocalAndSecureRemoteWebSockets(_ value: String) {
    #expect(BrainLaunch.sessionURL(" \(value) \n")?.absoluteString == value)
}
