import Foundation
import HypernousCore
import Testing
@testable import HypernousApp

@MainActor
@Test func hypernousStartsWithLimitedSharingAndNoSavedHistory() throws {
    let suite = "test.hypernous.\(UUID().uuidString)"
    let store = try #require(UserDefaults(suiteName: suite))
    defer { store.removePersistentDomain(forName: suite) }
    let fresh = AppState(store: store)
    #expect(fresh.captureMode == .app)
    #expect(fresh.sharedApp == nil)
    #expect(fresh.mode == .guide)
    #expect(fresh.confirmRisky)
    #expect(!fresh.driveConsent)
    #expect(!fresh.companion.memoryEnabled)
    #expect(!fresh.saveHistory)
    #expect(fresh.tasks.isEmpty)
    fresh.saveHistory = true
    #expect(store.bool(forKey: "hypernousSaveHistory"))
    fresh.saveHistory = false
    fresh.captureMode = .screen
    fresh.mode = .background
    fresh.companion.memoryEnabled = true
    let restored = AppState(store: store)
    #expect(restored.captureMode == .screen)
    #expect(restored.mode == .background)
    #expect(restored.companion.memoryEnabled)
    #expect(!restored.saveHistory)
}
