```mermaid
graph TD;
Lib.Adelic.Adeles.AdditiveCharBasic--> Lib.General.NumberTheory.Embeddings;
Lib.Adelic.Adeles.AdditiveCharBasic--> Lib.Adelic.Adeles.RationalPoints;
 
Lib.Adelic.Adeles.AdditiveCharDefs--> Lib.General.Groups.ValuationPair;
Lib.Adelic.Adeles.AdditiveCharDefs--> Lib.Adelic.Adeles.AdeleTopology;
 
Lib.Adelic.Adeles.AdeleIdempotent--> Lib.Adelic.Adeles.AdeleTopology;
 
Lib.Adelic.Adeles.AdeleSelfDual--> Lib.Adelic.Adeles.AdditiveCharBasic;
 
Lib.Adelic.Adeles.AdeleTopology--> Lib.Adelic.Adeles.CoprimeValuation;
Lib.Adelic.Adeles.AdeleTopology--> Lib.General.Analysis.OstrowskiTaussky;
 
Lib.Adelic.Adeles.AdelicAbs--> Lib.ClassField.HeckeL.EulerProduct;
 
Lib.Adelic.Adeles.AdelicModulus--> Lib.Adelic.Adeles.AdelicAbs;
Lib.Adelic.Adeles.AdelicModulus--> Lib.Adelic.Adeles.RationalPoints;
Lib.Adelic.Adeles.AdelicModulus--> Lib.General.Algebra.GeneralisedIndex;
Lib.Adelic.Adeles.AdelicModulus--> Lib.Weil.DualPair.Kronecker;
Lib.Adelic.Adeles.AdelicModulus--> Lib.General.Algebra.InertResidue;
 
Lib.Adelic.Adeles.CoprimeValuation--> Lib.General.LinearAlgebra.Base;
 
Lib.Adelic.Adeles.ExtensionByZero--> Lib.Weil.MixedModel.AdelicSum;
Lib.Adelic.Adeles.ExtensionByZero--> Lib.General.NumberTheory.LocalProduct;
 
Lib.Adelic.Adeles.FinitePlaceDensity--> Lib.DiscreteSeries.Bruhat.BigCell;
Lib.Adelic.Adeles.FinitePlaceDensity--> Lib.SiegelWeil.Mass.TorusMajorant;
Lib.Adelic.Adeles.FinitePlaceDensity--> Lib.Adelic.Adeles.ExtensionByZero;
 
Lib.Adelic.Adeles.IdeleHilbert90--> Lib.GaloisRep.Hilbert90.TameDescent;
 
Lib.Adelic.Adeles.LocalComponents--> Lib.Adelic.Unitary.SpaceDefs;
Lib.Adelic.Adeles.LocalComponents--> Lib.Adelic.Adeles.AdeleIdempotent;
 
Lib.Adelic.Adeles.MatrixApprox--> Lib.Adelic.Adeles.IdeleHilbert90;
Lib.Adelic.Adeles.MatrixApprox--> Lib.Adelic.Adeles.AdeleSelfDual;
 
Lib.Adelic.Adeles.NormAbsValue--> Lib.ClassField.Places.AdeleNorm;
Lib.Adelic.Adeles.NormAbsValue--> Lib.Adelic.Adeles.AdelicModulus;
 
Lib.Adelic.Adeles.OneSidedPoisson--> Lib.Adelic.Adeles.AdeleSelfDual;
 
Lib.Adelic.Adeles.RationalPoints--> Lib.Adelic.Unitary.SpaceDefs;
Lib.Adelic.Adeles.RationalPoints--> Lib.General.Analysis.FundamentalDomain;
 
Lib.Adelic.Cartan.ProjectiveModules--> Lib.ClassField.GaloisCohomology.DiscreteUnits;
 
Lib.Adelic.CuspForms.AlgebraicForms--> Lib.Adelic.CuspForms.HeckePolyEval;
Lib.Adelic.CuspForms.AlgebraicForms--> Lib.Adelic.CuspForms.WeightParameter;
 
Lib.Adelic.CuspForms.BaseLevel--> Lib.GaloisRep.Main.SphericalAllRanks;
 
Lib.Adelic.CuspForms.ClassReps--> Lib.GLn.SchurModule.WeightRepBasic;
Lib.Adelic.CuspForms.ClassReps--> Lib.Adelic.Landherr.WeakApprox;
 
Lib.Adelic.CuspForms.CuspStep--> Lib.Adelic.CuspForms.Petersson;
Lib.Adelic.CuspForms.CuspStep--> Lib.Weil.MixedModel.AdaptedSplitting;
 
Lib.Adelic.CuspForms.Definite--> Lib.Adelic.Reduction.Defs;
Lib.Adelic.CuspForms.Definite--> Lib.Adelic.Transference.MassBasic;
 
Lib.Adelic.CuspForms.DeltaForms--> Lib.Adelic.Hecke.ClassMean;
Lib.Adelic.CuspForms.DeltaForms--> Lib.GLn.Branching.BranchingVector;
 
Lib.Adelic.CuspForms.FormRepresentation--> Lib.Adelic.CuspForms.SmoothFormPairing;
Lib.Adelic.CuspForms.FormRepresentation--> Lib.GLn.SchurModule.SchurOrthogonality;
 
Lib.Adelic.CuspForms.HeckePolyEval--> Lib.Weil.Unramified.SphericalHecke;
 
Lib.Adelic.CuspForms.LevelForms--> Lib.GLn.Dual.ClassSum;
Lib.Adelic.CuspForms.LevelForms--> Lib.Adelic.CuspForms.ClassReps;
Lib.Adelic.CuspForms.LevelForms--> Lib.Adelic.CuspForms.SmoothFormPairing;
Lib.Adelic.CuspForms.LevelForms--> Lib.Weil.Unramified.UniformiserScalar;
Lib.Adelic.CuspForms.LevelForms--> Lib.DiscreteSeries.Holomorphic.HolomorphicChamber;
 
Lib.Adelic.CuspForms.Petersson--> Lib.Adelic.CuspForms.RealConvolution;
 
Lib.Adelic.CuspForms.RealConvolution--> Lib.Adelic.CuspForms.Definite;
Lib.Adelic.CuspForms.RealConvolution--> Lib.DiscreteSeries.Rigidity.KernelFixes;
 
Lib.Adelic.CuspForms.ReproducingKernel--> Lib.Adelic.CuspForms.CuspStep;
 
Lib.Adelic.CuspForms.SmoothFormPairing--> Lib.Weil.Unramified.SphericalHecke;
Lib.Adelic.CuspForms.SmoothFormPairing--> Lib.GLn.SchurModule.WeightRepBasic;
Lib.Adelic.CuspForms.SmoothFormPairing--> Lib.Adelic.CuspForms.RealConvolution;
 
Lib.Adelic.CuspForms.WeightParameter--> Lib.GLn.SchurModule.SchurOrthogonality;
Lib.Adelic.CuspForms.WeightParameter--> Lib.Adelic.CuspForms.Petersson;
 
Lib.Adelic.Hecke.ClassMean--> Lib.General.Measure.SubgroupIntegral;
 
Lib.Adelic.Hecke.ClassSumBounds--> Lib.Weil.Construction.FockThetaFunctions;
Lib.Adelic.Hecke.ClassSumBounds--> Lib.CM.FormalGroup.FormalHeight;
Lib.Adelic.Hecke.ClassSumBounds--> Lib.LocalGL.Green.LabelIdempotents;
Lib.Adelic.Hecke.ClassSumBounds--> Lib.SiegelWeil.Formula.ZeroTermHeight;
Lib.Adelic.Hecke.ClassSumBounds--> Lib.ClassField.HeckeCharacter.LevelModulus;
Lib.Adelic.Hecke.ClassSumBounds--> Lib.Cohomology.Etale.TestRings;
 
Lib.Adelic.Hecke.HeckeBasic--> Lib.General.LinearAlgebra.PartialDerivComm;
 
Lib.Adelic.Landherr.Landherr--> Lib.Adelic.Landherr.SumOfTwoSquares;
 
Lib.Adelic.Landherr.SumOfTwoSquares--> Lib.ClassField.Global.CMNorms;
 
Lib.Adelic.Landherr.WeakApprox--> Lib.Adelic.Adeles.MatrixApprox;
Lib.Adelic.Landherr.WeakApprox--> Lib.Adelic.Reduction.MinkowskiSecond;
 
Lib.Adelic.Poincare.BesselSubgroup--> Lib.DiscreteSeries.Bruhat.FloorGroups;
 
Lib.Adelic.Poincare.MiddleGroupEmbedding--> Lib.DiscreteSeries.Bruhat.BigCell;
 
Lib.Adelic.QuotientMeasure.CocompactIntegrable--> Lib.Adelic.QuotientMeasure.IwasawaIntegration;
 
Lib.Adelic.QuotientMeasure.IwasawaIntegration--> Lib.Adelic.QuotientMeasure.Unimodular;
 
Lib.Adelic.QuotientMeasure.Packing--> Lib.General.Measure.SubgroupIntegral;
 
Lib.Adelic.QuotientMeasure.PeriodicMean--> Lib.Weil.Construction.SubmoduleNormedSpace;
Lib.Adelic.QuotientMeasure.PeriodicMean--> Lib.DiscreteSeries.CuspKernel.CircleMean;
 
Lib.Adelic.QuotientMeasure.Unimodular--> Lib.Adelic.QuotientMeasure.Packing;
Lib.Adelic.QuotientMeasure.Unimodular--> Lib.DiscreteSeries.CuspKernel.CircleMean;
 
Lib.Adelic.Reduction.Defs--> Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs;
Lib.Adelic.Reduction.Defs--> Lib.Adelic.Reduction.MahlerForms;
 
Lib.Adelic.Reduction.FirstMinimum--> Lib.Adelic.Unitary.SpaceBasic;
 
Lib.Adelic.Reduction.MahlerForms--> Lib.Adelic.Reduction.MinkowskiSecond;
 
Lib.Adelic.Reduction.MinkowskiSecond--> Lib.GaloisRep.BaseChange.OrbitClassSum;
Lib.Adelic.Reduction.MinkowskiSecond--> Lib.Adelic.Witt.SpaceOperations;
 
Lib.Adelic.Transference.MassBasic--> Lib.Adelic.Adeles.AdditiveCharBasic;
Lib.Adelic.Transference.MassBasic--> Lib.Adelic.Reduction.FirstMinimum;
Lib.Adelic.Transference.MassBasic--> Lib.Adelic.Reduction.MahlerForms;
 
Lib.Adelic.Unitary.CongruenceLevel--> Lib.General.Groups.CompactMean;
Lib.Adelic.Unitary.CongruenceLevel--> Lib.General.LinearAlgebra.ColumnLattices;
Lib.Adelic.Unitary.CongruenceLevel--> Lib.Adelic.Adeles.LocalComponents;
 
Lib.Adelic.Unitary.SpaceBasic--> Lib.Adelic.Reduction.MinkowskiSecond;
 
Lib.Adelic.Unitary.SpaceDefs--> Lib.General.Measure.SubgroupIntegral;
Lib.Adelic.Unitary.SpaceDefs--> Lib.Adelic.Adeles.AdditiveCharDefs;
Lib.Adelic.Unitary.SpaceDefs--> Lib.General.LinearAlgebra.ValuedMatrix;
 
Lib.Adelic.Unitary.SpaceGram--> Lib.Weil.GaussSum.LocalHomUnit;
Lib.Adelic.Unitary.SpaceGram--> Lib.Adelic.Unitary.SpaceDefs;
 
Lib.Adelic.Witt.FrameAction--> Lib.General.LinearAlgebra.ColumnLattices;
 
Lib.Adelic.Witt.MaximalCompact--> Lib.Adelic.Witt.SpaceOperations;
Lib.Adelic.Witt.MaximalCompact--> Lib.General.LinearAlgebra.ExpSurjective;
 
Lib.Adelic.Witt.SpaceOperations--> Lib.GaloisRep.Hilbert90.UnitaryHilbert90;
Lib.Adelic.Witt.SpaceOperations--> Lib.DiscreteSeries.Bruhat.EichlerMaps;
Lib.Adelic.Witt.SpaceOperations--> Lib.Adelic.Adeles.AdelicModulus;
 
Lib.Analytic.DirichletTheta.MellinTheta--> Lib.Analytic.PolyaVinogradov.PolyaVinogradov;
 
Lib.Analytic.Landau.PolarLandau--> Lib.General.NumberTheory.QuadFieldSplitting;
 
Lib.Analytic.PolyaVinogradov.PolyaVinogradov--> Lib.General.NumberTheory.ZeroSymmetry;
 
Lib.Analytic.Primes.AuxiliaryPrimes--> Lib.Analytic.DirichletTheta.MellinTheta;
Lib.Analytic.Primes.AuxiliaryPrimes--> Lib.Analytic.Landau.PolarLandau;
 
Lib.Analytic.QuadraticTwist.ZeroFreeTwist--> Lib.Analytic.Primes.AuxiliaryPrimes;
 
Lib.ClassField.Chebotarev.FrobeniusFilter--> Lib.GaloisRep.Pseudocharacter.FibreSum;
Lib.ClassField.Chebotarev.FrobeniusFilter--> Lib.ClassField.Global.NormTheorems;
 
Lib.ClassField.GaloisCohomology.ContinuousCocycles--> Lib.General.LinearAlgebra.Base;
 
Lib.ClassField.GaloisCohomology.CupProduct--> Lib.ClassField.GaloisCohomology.DiscreteUnits;
 
Lib.ClassField.GaloisCohomology.CyclicClass--> Lib.ClassField.GaloisCohomology.ContinuousCocycles;
Lib.ClassField.GaloisCohomology.CyclicClass--> Lib.ClassField.Places.GaloisDefs;
 
Lib.ClassField.GaloisCohomology.CyclicNorm--> Lib.ClassField.GreenbergWiles.ExtendCharacter;
Lib.ClassField.GaloisCohomology.CyclicNorm--> Lib.ClassField.GaloisCohomology.SylowReduction;
 
Lib.ClassField.GaloisCohomology.DiscreteUnits--> Lib.General.Groups.RatModInt;
Lib.ClassField.GaloisCohomology.DiscreteUnits--> Lib.ClassField.Places.ProfiniteGalois;
 
Lib.ClassField.GaloisCohomology.SylowReduction--> Lib.ClassField.GaloisCohomology.CupProduct;
Lib.ClassField.GaloisCohomology.SylowReduction--> Lib.ClassField.Places.UnramifiedCharacters;
 
Lib.ClassField.GaloisCohomology.TameCocycles--> Lib.ClassField.GreenbergWiles.SelmerMembership;
 
Lib.ClassField.Global.AlbertBrauerHasseNoether--> Lib.Adelic.Adeles.NormAbsValue;
Lib.ClassField.Global.AlbertBrauerHasseNoether--> Lib.ClassField.HeckeL.HeckeContinuation;
Lib.ClassField.Global.AlbertBrauerHasseNoether--> Lib.ClassField.Local.ArtinMapAtPlace;
 
Lib.ClassField.Global.ArtinReciprocity--> Lib.ClassField.Global.AlbertBrauerHasseNoether;
 
Lib.ClassField.Global.Avatars--> Lib.ClassField.Chebotarev.FrobeniusFilter;
 
Lib.ClassField.Global.CMNorms--> Lib.General.NumberTheory.UpsilonValues;
Lib.ClassField.Global.CMNorms--> Lib.Adelic.Reduction.FirstMinimum;
Lib.ClassField.Global.CMNorms--> Lib.ClassField.Global.NormTheorems;
 
Lib.ClassField.Global.NormTheorems--> Lib.ClassField.Global.ArtinReciprocity;
 
Lib.ClassField.GreenbergWiles.EquivariantUnits--> Lib.ClassField.GreenbergWiles.SelmerBasic;
 
Lib.ClassField.GreenbergWiles.ExtendCharacter--> Lib.ClassField.Places.CyclotomicCharacter;
Lib.ClassField.GreenbergWiles.ExtendCharacter--> Lib.ClassField.GaloisCohomology.CupProduct;
 
Lib.ClassField.GreenbergWiles.GreenbergWilesBound--> Lib.ClassField.GreenbergWiles.ProjectiveCount;
 
Lib.ClassField.GreenbergWiles.ProjectiveCount--> Lib.ClassField.GreenbergWiles.SplitPrimeReciprocity;
 
Lib.ClassField.GreenbergWiles.SelmerBasic--> Lib.ClassField.Global.Avatars;
 
Lib.ClassField.GreenbergWiles.SelmerMembership--> Lib.Cyclotomic.Stickelberger.GaussSums;
Lib.ClassField.GreenbergWiles.SelmerMembership--> Lib.ClassField.GreenbergWiles.SelmerRelations;
 
Lib.ClassField.GreenbergWiles.SelmerRelations--> Lib.ClassField.GreenbergWiles.GreenbergWilesBound;
 
Lib.ClassField.GreenbergWiles.SplitPrimeReciprocity--> Lib.ClassField.GreenbergWiles.EquivariantUnits;
 
Lib.ClassField.Grunwald.Grunwald--> Lib.GaloisRep.WeightCongruence.WeightCongruence;
Lib.ClassField.Grunwald.Grunwald--> Lib.ClassField.Places.Conjugation;
 
Lib.ClassField.HeckeCharacter.CharacterConjugates--> Lib.ClassField.GreenbergWiles.ExtendCharacter;
Lib.ClassField.HeckeCharacter.CharacterConjugates--> Lib.ClassField.Places.UnramifiedCharacters;
Lib.ClassField.HeckeCharacter.CharacterConjugates--> Lib.ClassField.HeckeCharacter.CharacterLevels;
 
Lib.ClassField.HeckeCharacter.CharacterDefs--> Lib.ClassField.HeckeL.EulerProduct;
 
Lib.ClassField.HeckeCharacter.CharacterLevels--> Lib.ClassField.Places.AdeleNorm;
Lib.ClassField.HeckeCharacter.CharacterLevels--> Lib.ClassField.HeckeCharacter.CharacterDefs;
 
Lib.ClassField.HeckeCharacter.CharOfDet--> Lib.Weil.DualPair.PairReal;
Lib.ClassField.HeckeCharacter.CharOfDet--> Lib.ClassField.HeckeCharacter.LineParabolic;
 
Lib.ClassField.HeckeCharacter.LevelModulus--> Lib.Adelic.CuspForms.LevelForms;
Lib.ClassField.HeckeCharacter.LevelModulus--> Lib.Weil.CompactLift.BranchingPeriod;
Lib.ClassField.HeckeCharacter.LevelModulus--> Lib.Weil.DualPair.ModularDataDecay;
Lib.ClassField.HeckeCharacter.LevelModulus--> Lib.Weil.DualPair.ThetaIntegralLaws;
 
Lib.ClassField.HeckeCharacter.LineParabolic--> Lib.Adelic.Adeles.ExtensionByZero;
Lib.ClassField.HeckeCharacter.LineParabolic--> Lib.Weil.GaussSum.ShearInvariance;
Lib.ClassField.HeckeCharacter.LineParabolic--> Lib.ClassField.HeckeL.AutCharLFunction;
Lib.ClassField.HeckeCharacter.LineParabolic--> Lib.Adelic.CuspForms.Petersson;
Lib.ClassField.HeckeCharacter.LineParabolic--> Lib.SiegelWeil.SingularForms.AdaptedHom;
 
Lib.ClassField.HeckeCharacter.LocalCharacters--> Lib.ClassField.HeckeCharacter.CharOfDet;
 
Lib.ClassField.HeckeCharacter.SplittingCharExists--> Lib.ClassField.Global.CMNorms;
 
Lib.ClassField.HeckeCharacter.SplittingCharOnU1--> Lib.ClassField.HeckeCharacter.CharacterConjugates;
Lib.ClassField.HeckeCharacter.SplittingCharOnU1--> Lib.Weil.Construction.PairDefs;
 
Lib.ClassField.HeckeL.AutCharLFunction--> Lib.ClassField.HeckeL.HeckeContinuation;
Lib.ClassField.HeckeL.AutCharLFunction--> Lib.ClassField.HeckeCharacter.SplittingCharOnU1;
 
Lib.ClassField.HeckeL.EulerProduct--> Lib.ClassField.GaloisCohomology.CyclicClass;
Lib.ClassField.HeckeL.EulerProduct--> Lib.PadicHodge.Crystalline.NonUnitalUnits;
Lib.ClassField.HeckeL.EulerProduct--> Lib.Adelic.Adeles.AdeleIdempotent;
 
Lib.ClassField.HeckeL.HeckeContinuation--> Lib.General.Analysis.HolomorphicIntegral;
Lib.ClassField.HeckeL.HeckeContinuation--> Lib.ClassField.Places.AdeleNorm;
Lib.ClassField.HeckeL.HeckeContinuation--> Lib.ClassField.HeckeL.IdelicThetaSum;
Lib.ClassField.HeckeL.HeckeContinuation--> Lib.Adelic.Adeles.MatrixApprox;
 
Lib.ClassField.HeckeL.IdelicThetaSum--> Lib.Adelic.Adeles.AdelicModulus;
 
Lib.ClassField.Local.ArtinMapAtPlace--> Lib.ClassField.Places.AdeleNorm;
Lib.ClassField.Local.ArtinMapAtPlace--> Lib.ClassField.LocalDuality.RealPlaceSymbols;
 
Lib.ClassField.LocalDuality.CrystallineDuality--> Lib.PadicHodge.BlochKato.BlochKato;
Lib.ClassField.LocalDuality.CrystallineDuality--> Lib.CM.FormalGroup.FormalHeight;
Lib.ClassField.LocalDuality.CrystallineDuality--> Lib.Weil.Construction.FockThetaFunctions;
 
Lib.ClassField.LocalDuality.RealPlaceSymbols--> Lib.Adelic.Cartan.ProjectiveModules;
Lib.ClassField.LocalDuality.RealPlaceSymbols--> Lib.ClassField.GaloisCohomology.CyclicNorm;
Lib.ClassField.LocalDuality.RealPlaceSymbols--> Lib.ClassField.Places.TameInertia;
Lib.ClassField.LocalDuality.RealPlaceSymbols--> Lib.ClassField.Places.DecompositionLocal;
 
Lib.ClassField.Places.AdeleNorm--> Lib.General.Groups.ArtinDefs;
Lib.ClassField.Places.AdeleNorm--> Lib.Adelic.Adeles.IdeleHilbert90;
Lib.ClassField.Places.AdeleNorm--> Lib.Adelic.Adeles.RationalPoints;
 
Lib.ClassField.Places.Conjugation--> Lib.ClassField.Places.SelmerDefs;
Lib.ClassField.Places.Conjugation--> Lib.ClassField.Global.Avatars;
 
Lib.ClassField.Places.CyclotomicCharacter--> Lib.ClassField.Places.ProfiniteGalois;
 
Lib.ClassField.Places.CyclotomicRamification--> Lib.ClassField.Places.FrobeniusOnRoots;
Lib.ClassField.Places.CyclotomicRamification--> Lib.ClassField.Places.TameInertia;
 
Lib.ClassField.Places.DecompositionLocal--> Lib.ClassField.Places.FrobeniusOnRoots;
 
Lib.ClassField.Places.FrobeniusOnRoots--> Lib.ClassField.Places.PadicDecomposition;
 
Lib.ClassField.Places.GaloisDefs--> Lib.General.LinearAlgebra.Base;
 
Lib.ClassField.Places.LocalBasics--> Lib.Cyclotomic.Voronoi.StickelbergerInteger;
Lib.ClassField.Places.LocalBasics--> Lib.Cyclotomic.Kolyvagin.Components;
 
Lib.ClassField.Places.LocalDefs--> Lib.ClassField.GaloisCohomology.CyclicClass;
Lib.ClassField.Places.LocalDefs--> Lib.General.Analysis.OstrowskiTaussky;
 
Lib.ClassField.Places.LocalExtension--> Lib.ClassField.Places.LocalFrobenius;
 
Lib.ClassField.Places.LocalFrobenius--> Lib.General.Groups.ArtinDefs;
Lib.ClassField.Places.LocalFrobenius--> Lib.ClassField.Places.Places;
 
Lib.ClassField.Places.PadicDecomposition--> Lib.PadicHodge.PeriodRings.CpIntegers;
Lib.ClassField.Places.PadicDecomposition--> Lib.ClassField.Places.UnramifiedCharacters;
 
Lib.ClassField.Places.Places--> Lib.Adelic.Adeles.CoprimeValuation;
Lib.ClassField.Places.Places--> Lib.ClassField.Places.CyclotomicCharacter;
 
Lib.ClassField.Places.ProfiniteGalois--> Lib.ClassField.Places.LocalDefs;
 
Lib.ClassField.Places.SelmerDefs--> Lib.Adelic.Adeles.LocalComponents;
Lib.ClassField.Places.SelmerDefs--> Lib.General.NumberTheory.StableLattice;
Lib.ClassField.Places.SelmerDefs--> Lib.ClassField.HeckeCharacter.CharacterLevels;
Lib.ClassField.Places.SelmerDefs--> Lib.ClassField.Local.ArtinMapAtPlace;
 
Lib.ClassField.Places.TameInertia--> Lib.ClassField.GaloisCohomology.SylowReduction;
 
Lib.ClassField.Places.UnramifiedCharacters--> Lib.General.Algebra.AdicRingHomExt;
Lib.ClassField.Places.UnramifiedCharacters--> Lib.ClassField.Places.LocalExtension;
 
Lib.CM.FormalGroup.FormalHeight--> Lib.CM.Genus.QuadraticZeta;
Lib.CM.FormalGroup.FormalHeight--> Lib.CM.MainTheorem.ConjugateCurve;
Lib.CM.FormalGroup.FormalHeight--> Lib.CM.KroneckerLimit.LogTheta;
 
Lib.CM.Genus.QuadraticZeta--> Lib.Analytic.Landau.PolarLandau;
Lib.CM.Genus.QuadraticZeta--> Lib.GaloisRep.Main.LocalEmbedding;
 
Lib.CM.KroneckerLimit.LogTheta--> Lib.ClassField.Places.UnramifiedCharacters;
Lib.CM.KroneckerLimit.LogTheta--> Lib.CM.LocalHeight.IsogenyIntegrality;
 
Lib.CM.LocalHeight.EulerAdditionFormula--> Lib.CM.KroneckerLimit.LogTheta;
 
Lib.CM.LocalHeight.IntegralParameter--> Lib.General.Algebra.AdicRingHomExt;
Lib.CM.LocalHeight.IntegralParameter--> Lib.General.Algebra.JetChainRule;
 
Lib.CM.LocalHeight.IsogenyIntegrality--> Lib.CM.LocalHeight.IntegralParameter;
 
Lib.CM.MainTheorem.ConjugateCurve--> Lib.CM.LocalHeight.IsogenyIntegrality;
 
Lib.CM.Reciprocity.SemilinearWeilLaw--> Lib.Weil.Lift.Staircase;
 
Lib.CM.Sigma.CurveTheta--> Lib.Shimura.ComplexTheta.CanonicalMultiplier;
Lib.CM.Sigma.CurveTheta--> Lib.General.NumberTheory.QuadFieldSplitting;
Lib.CM.Sigma.CurveTheta--> Lib.CM.Sigma.SigmaFunction;
 
Lib.CM.Sigma.PadicSeriesDefs--> Lib.CM.Sigma.CurveTheta;
 
Lib.CM.Sigma.SigmaFunction--> Lib.Shimura.ComplexTheta.ThetaDimension;
Lib.CM.Sigma.SigmaFunction--> Lib.General.LinearAlgebra.HuaIntegral;
 
Lib.Cohomology.Duality.Contraction--> Lib.Cohomology.Etale.ConnectedComponents;
Lib.Cohomology.Duality.Contraction--> Lib.Cohomology.Hodge.HodgeSite;
 
Lib.Cohomology.Etale.AcyclicTests--> Lib.Cohomology.Etale.TestEnvelope;
Lib.Cohomology.Etale.AcyclicTests--> Lib.Cohomology.Etale.FilteredColimits;
Lib.Cohomology.Etale.AcyclicTests--> Lib.Cohomology.Etale.BijectiveComparisons;
 
Lib.Cohomology.Etale.BijectiveComparisons--> Lib.General.Algebra.DisjointUnions;
 
Lib.Cohomology.Etale.ClosedClasses--> Lib.Cohomology.Etale.Partitions;
 
Lib.Cohomology.Etale.ConnectedComponents--> Lib.General.Algebra.TensorCohomology;
Lib.Cohomology.Etale.ConnectedComponents--> Lib.Cohomology.Etale.ContinuityAtlas;
 
Lib.Cohomology.Etale.ContinuityAtlas--> Lib.Cohomology.Etale.AcyclicTests;
Lib.Cohomology.Etale.ContinuityAtlas--> Lib.Cohomology.Etale.Partitions;
 
Lib.Cohomology.Etale.Defs--> Lib.General.LinearAlgebra.Base;
 
Lib.Cohomology.Etale.EllAdicCohomology--> Lib.PadicComparison.Crystalline.PeriodLifting;
 
Lib.Cohomology.Etale.FilteredColimits--> Lib.General.Algebra.CechDescent;
 
Lib.Cohomology.Etale.Functoriality--> Lib.Cohomology.Etale.Defs;
 
Lib.Cohomology.Etale.GluingWithSupports--> Lib.Cohomology.Etale.RelativeChains;
Lib.Cohomology.Etale.GluingWithSupports--> Lib.General.Geometry.OpenSubfunctors;
 
Lib.Cohomology.Etale.Partitions--> Lib.General.Geometry.LocalTerms;
Lib.Cohomology.Etale.Partitions--> Lib.Cohomology.Etale.BijectiveComparisons;
 
Lib.Cohomology.Etale.ProperFunctors--> Lib.Cohomology.ProperBaseChange.ValuativeDensity;
 
Lib.Cohomology.Etale.Relations--> Lib.Cohomology.Etale.Partitions;
 
Lib.Cohomology.Etale.RelativeChains--> Lib.Cohomology.Hodge.CupProduct;
Lib.Cohomology.Etale.RelativeChains--> Lib.Cohomology.Etale.Relations;
 
Lib.Cohomology.Etale.TestCohomology--> Lib.Cohomology.Etale.Defs;
Lib.Cohomology.Etale.TestCohomology--> Lib.General.Algebra.AdicRingHomExt;
 
Lib.Cohomology.Etale.TestEnvelope--> Lib.Cohomology.Etale.TestRings;
 
Lib.Cohomology.Etale.TestRings--> Lib.Cohomology.Etale.TestCohomology;
 
Lib.Cohomology.Hodge.CupProduct--> Lib.Cohomology.Etale.BijectiveComparisons;
 
Lib.Cohomology.Hodge.DepthVanishing--> Lib.General.Geometry.ChartedSchemes;
 
Lib.Cohomology.Hodge.DiagonalClass--> Lib.Cohomology.Hodge.PointClass;
 
Lib.Cohomology.Hodge.FixedPointFormula--> Lib.Cohomology.Hodge.DiagonalClass;
 
Lib.Cohomology.Hodge.GrothendieckSymbol--> Lib.Cohomology.Hodge.Kunneth;
 
Lib.Cohomology.Hodge.HodgeSite--> Lib.General.Geometry.EtaleCharts;
 
Lib.Cohomology.Hodge.Kunneth--> Lib.Cohomology.Duality.Contraction;
Lib.Cohomology.Hodge.Kunneth--> Lib.Cohomology.Hodge.DepthVanishing;
 
Lib.Cohomology.Hodge.PointClass--> Lib.Cohomology.WoodsHole.IsolatedCoincidences;
Lib.Cohomology.Hodge.PointClass--> Lib.Cohomology.Hodge.GrothendieckSymbol;
 
Lib.Cohomology.Hodge.WitnessCocycles--> Lib.Cohomology.Etale.Functoriality;
 
Lib.Cohomology.Kunneth.LerayHirschBasis--> Lib.Cohomology.ProperBaseChange.PointwiseTests;
 
Lib.Cohomology.PointClass.GaloisRep--> Lib.Shimura.Eigenspace.EigenQuotient;
Lib.Cohomology.PointClass.GaloisRep--> Lib.PadicComparison.HodgeTate.HodgeTateVectors;
Lib.Cohomology.PointClass.GaloisRep--> Lib.General.Geometry.Lefschetz;
Lib.Cohomology.PointClass.GaloisRep--> Lib.Cohomology.PointClass.ProjectivePointClass;
 
Lib.Cohomology.PointClass.HomogeneousCoords--> Lib.General.Geometry.ProperAtlas;
 
Lib.Cohomology.PointClass.LinePointClass--> Lib.Cohomology.ProjectiveLine.NormalizationPullback;
Lib.Cohomology.PointClass.LinePointClass--> Lib.PadicComparison.HodgeTate.GaloisTwist;
Lib.Cohomology.PointClass.LinePointClass--> Lib.Cohomology.Hodge.PointClass;
 
Lib.Cohomology.PointClass.LocusEquations--> Lib.General.Geometry.EtaleCharts;
 
Lib.Cohomology.PointClass.PointClassProduct--> Lib.Cohomology.Hodge.FixedPointFormula;
 
Lib.Cohomology.PointClass.ProjectivePointClass--> Lib.Cohomology.PointClass.LinePointClass;
Lib.Cohomology.PointClass.ProjectivePointClass--> Lib.Cohomology.PointClass.PointClassProduct;
 
Lib.Cohomology.ProjectiveLine.LineChernClass--> Lib.Cohomology.Duality.Contraction;
 
Lib.Cohomology.ProjectiveLine.NormalizationPullback--> Lib.PadicComparison.Primitive.TiltedTheory;
Lib.Cohomology.ProjectiveLine.NormalizationPullback--> Lib.Cohomology.ProjectiveLine.PerfectLine;
Lib.Cohomology.ProjectiveLine.NormalizationPullback--> Lib.PadicComparison.Duality.IntegrationOverLine;
Lib.Cohomology.ProjectiveLine.NormalizationPullback--> Lib.Cohomology.Kunneth.LerayHirschBasis;
Lib.Cohomology.ProjectiveLine.NormalizationPullback--> Lib.Cohomology.PointClass.LocusEquations;
Lib.Cohomology.ProjectiveLine.NormalizationPullback--> Lib.Cohomology.PointClass.HomogeneousCoords;
 
Lib.Cohomology.ProjectiveLine.PerfectLine--> Lib.PadicComparison.Descent.AlmostAcyclic;
Lib.Cohomology.ProjectiveLine.PerfectLine--> Lib.PadicComparison.HodgeTate.HodgeTatePairs;
 
Lib.Cohomology.ProperBaseChange.FieldExtension--> Lib.General.Geometry.ProperSchemes;
 
Lib.Cohomology.ProperBaseChange.KummerLine--> Lib.PadicComparison.Descent.ReductionModP;
 
Lib.Cohomology.ProperBaseChange.PointwiseTests--> Lib.Cohomology.ProjectiveLine.LineChernClass;
Lib.Cohomology.ProperBaseChange.PointwiseTests--> Lib.Cohomology.ProperBaseChange.FieldExtension;
 
Lib.Cohomology.ProperBaseChange.ProperBaseChange--> Lib.Cohomology.ProperBaseChange.SubringSplitting;
Lib.Cohomology.ProperBaseChange.ProperBaseChange--> Lib.Cohomology.Etale.ProperFunctors;
 
Lib.Cohomology.ProperBaseChange.SubringSplitting--> Lib.Cohomology.ProperBaseChange.KummerLine;
 
Lib.Cohomology.ProperBaseChange.ValuativeDensity--> Lib.Cohomology.Etale.ConnectedComponents;
 
Lib.Cohomology.SmoothBaseChange.SmoothBaseChange--> Lib.ClassField.Places.DecompositionLocal;
Lib.Cohomology.SmoothBaseChange.SmoothBaseChange--> Lib.Cohomology.ProjectiveLine.NormalizationPullback;
Lib.Cohomology.SmoothBaseChange.SmoothBaseChange--> Lib.General.Geometry.ChartedSchemes;
Lib.Cohomology.SmoothBaseChange.SmoothBaseChange--> Lib.PadicComparison.Primitive.PrimitivePeriods;
 
Lib.Cohomology.WoodsHole.IsolatedCoincidences--> Lib.Cohomology.PointClass.LocusEquations;
 
Lib.Cyclotomic.Kolyvagin.ComponentBound--> Lib.PadicHodge.Crystalline.RegularityFrobenius;
Lib.Cyclotomic.Kolyvagin.ComponentBound--> Lib.ClassField.GaloisCohomology.TameCocycles;
 
Lib.Cyclotomic.Kolyvagin.Components--> Lib.ClassField.Places.Conjugation;
 
Lib.Cyclotomic.OddSha.OddShaBound--> Lib.Cyclotomic.Kolyvagin.ComponentBound;
 
Lib.Cyclotomic.Stickelberger.GaussSums--> Lib.ClassField.Places.LocalBasics;
 
Lib.Cyclotomic.Voronoi.StickelbergerInteger--> Lib.General.NumberTheory.ZeroSymmetry;
 
Lib.DiscreteSeries.Bessel.BesselNormInvariance--> Lib.DiscreteSeries.CuspKernel.BesselSchurBound;
 
Lib.DiscreteSeries.Bessel.RealMeasures--> Lib.DiscreteSeries.Bessel.UnipotentCoords;
Lib.DiscreteSeries.Bessel.RealMeasures--> Lib.DiscreteSeries.Haar.RegularRepL2;
 
Lib.DiscreteSeries.Bessel.UnipotentCoords--> Lib.Adelic.Poincare.MiddleGroupEmbedding;
Lib.DiscreteSeries.Bessel.UnipotentCoords--> Lib.DiscreteSeries.Haar.HaarMass;
 
Lib.DiscreteSeries.Bruhat.BigCell--> Lib.General.Measure.SubgroupIntegral;
Lib.DiscreteSeries.Bruhat.BigCell--> Lib.Adelic.Poincare.BesselSubgroup;
Lib.DiscreteSeries.Bruhat.BigCell--> Lib.General.Measure.Place;
 
Lib.DiscreteSeries.Bruhat.ComplexFloorMeasure--> Lib.DiscreteSeries.Bruhat.ComplexPlace;
 
Lib.DiscreteSeries.Bruhat.ComplexPlace--> Lib.DiscreteSeries.Bessel.RealMeasures;
 
Lib.DiscreteSeries.Bruhat.EichlerMaps--> Lib.Adelic.Witt.FrameAction;
 
Lib.DiscreteSeries.Bruhat.FloorGroups--> Lib.Adelic.Witt.FrameAction;
 
Lib.DiscreteSeries.Character.FormalDegree--> Lib.DiscreteSeries.Character.SectorBound;
 
Lib.DiscreteSeries.Character.KTypeMultiplicity--> Lib.DiscreteSeries.Character.LaurentAlternants;
Lib.DiscreteSeries.Character.KTypeMultiplicity--> Lib.GLn.SchurModule.SchurOrthogonality;
 
Lib.DiscreteSeries.Character.LaurentAlternants--> Lib.General.LinearAlgebra.ExpSurjective;
 
Lib.DiscreteSeries.Character.SectorBound--> Lib.DiscreteSeries.Character.KTypeMultiplicity;
 
Lib.DiscreteSeries.Character.WeylTrace--> Lib.Shimura.TraceFormula.DefiniteTrace;
Lib.DiscreteSeries.Character.WeylTrace--> Lib.Adelic.CuspForms.WeightParameter;
 
Lib.DiscreteSeries.CuspKernel.BesselSchurBound--> Lib.DiscreteSeries.Bessel.UnipotentCoords;
 
Lib.DiscreteSeries.CuspKernel.BumpConvolution--> Lib.DiscreteSeries.Haar.RegularRepL2;
 
Lib.DiscreteSeries.CuspKernel.CircleMean--> Lib.General.Analysis.ZpowSum;
 
Lib.DiscreteSeries.CuspKernel.SchurOrthogonality--> Lib.DiscreteSeries.FlenstedJensen.CasimirOnPsi;
Lib.DiscreteSeries.CuspKernel.SchurOrthogonality--> Lib.DiscreteSeries.Rigidity.AnalyticVectors;
Lib.DiscreteSeries.CuspKernel.SchurOrthogonality--> Lib.DiscreteSeries.FlenstedJensen.PsiDecay;
Lib.DiscreteSeries.CuspKernel.SchurOrthogonality--> Lib.DiscreteSeries.FlenstedJensen.KTypeProjection;
Lib.DiscreteSeries.CuspKernel.SchurOrthogonality--> Lib.DiscreteSeries.CuspKernel.BumpConvolution;
 
Lib.DiscreteSeries.FlenstedJensen.CasimirOnPsi--> Lib.DiscreteSeries.FlenstedJensen.PsiSmooth;
Lib.DiscreteSeries.FlenstedJensen.CasimirOnPsi--> Lib.General.LinearAlgebra.SmoothMatrices;
 
Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance--> Lib.DiscreteSeries.Rigidity.CasimirBound;
Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance--> Lib.DiscreteSeries.Holomorphic.MinorEquivariance;
 
Lib.DiscreteSeries.FlenstedJensen.KTypeProjection--> Lib.DiscreteSeries.FlenstedJensen.PsiBasic;
 
Lib.DiscreteSeries.FlenstedJensen.PsiBasic--> Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance;
Lib.DiscreteSeries.FlenstedJensen.PsiBasic--> Lib.DiscreteSeries.Holomorphic.HolomorphicExtension;
 
Lib.DiscreteSeries.FlenstedJensen.PsiDecay--> Lib.General.LinearAlgebra.BlockDiagonalDet;
 
Lib.DiscreteSeries.FlenstedJensen.PsiSmooth--> Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance;
 
Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs--> Lib.General.LinearAlgebra.PartialDerivComm;
Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs--> Lib.DiscreteSeries.Haar.CompactDualMeasure;
 
Lib.DiscreteSeries.FlenstedJensen.RightDerivatives--> Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs;
 
Lib.DiscreteSeries.FlenstedJensen.TailBounds--> Lib.DiscreteSeries.CuspKernel.SchurOrthogonality;
 
Lib.DiscreteSeries.Haar.CompactDualMeasure--> Lib.DiscreteSeries.Haar.LogDerivative;
 
Lib.DiscreteSeries.Haar.HaarColumnChart--> Lib.DiscreteSeries.Haar.CompactDualMeasure;
 
Lib.DiscreteSeries.Haar.HaarMass--> Lib.DiscreteSeries.FlenstedJensen.RightDerivatives;
Lib.DiscreteSeries.Haar.HaarMass--> Lib.DiscreteSeries.Haar.SphereFibreIntegral;
Lib.DiscreteSeries.Haar.HaarMass--> Lib.Adelic.QuotientMeasure.CocompactIntegrable;
 
Lib.DiscreteSeries.Haar.LogDerivative--> Lib.DiscreteSeries.Haar.SkewCoordinates;
 
Lib.DiscreteSeries.Haar.RegularRepL2--> Lib.DiscreteSeries.Haar.HaarMass;
 
Lib.DiscreteSeries.Haar.SkewCoordinates--> Lib.DiscreteSeries.Haar.UnitaryNorm;
 
Lib.DiscreteSeries.Haar.SphereFibreIntegral--> Lib.DiscreteSeries.Haar.HaarColumnChart;
 
Lib.DiscreteSeries.Haar.UnitaryNorm--> Lib.General.LinearAlgebra.HuaIntegral;
 
Lib.DiscreteSeries.Holomorphic.HolomorphicChamber--> Lib.DiscreteSeries.Holomorphic.HolomorphicMinor;
 
Lib.DiscreteSeries.Holomorphic.HolomorphicExtension--> Lib.DiscreteSeries.Rigidity.CasimirBound;
Lib.DiscreteSeries.Holomorphic.HolomorphicExtension--> Lib.DiscreteSeries.Holomorphic.MinorEquivariance;
 
Lib.DiscreteSeries.Holomorphic.HolomorphicMinor--> Lib.DiscreteSeries.FlenstedJensen.TailBounds;
 
Lib.DiscreteSeries.Holomorphic.MinorEquivariance--> Lib.General.LinearAlgebra.ExpSurjective;
 
Lib.DiscreteSeries.Holomorphic.NearMaximum--> Lib.Weil.Lift.Staircase;
 
Lib.DiscreteSeries.Rigidity.AnalyticVectors--> Lib.General.LinearAlgebra.ExpSurjective;
Lib.DiscreteSeries.Rigidity.AnalyticVectors--> Lib.DiscreteSeries.Rigidity.CasimirGrowth;
 
Lib.DiscreteSeries.Rigidity.CasimirBound--> Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs;
 
Lib.DiscreteSeries.Rigidity.CasimirGrowth--> Lib.DiscreteSeries.Rigidity.HighestVectors;
 
Lib.DiscreteSeries.Rigidity.HighestVectors--> Lib.General.LinearAlgebra.CommonEigenvectors;
Lib.DiscreteSeries.Rigidity.HighestVectors--> Lib.DiscreteSeries.Rigidity.CasimirBound;
 
Lib.DiscreteSeries.Rigidity.KernelFixes--> Lib.DiscreteSeries.CuspKernel.SchurOrthogonality;
 
Lib.DiscreteSeries.Theta.FischerDecomposition--> Lib.GLn.SchurModule.Nabla;
Lib.DiscreteSeries.Theta.FischerDecomposition--> Lib.DiscreteSeries.Theta.OscillatorDefs;
Lib.DiscreteSeries.Theta.FischerDecomposition--> Lib.DiscreteSeries.Rigidity.HighestVectors;
 
Lib.DiscreteSeries.Theta.HoweArgument--> Lib.DiscreteSeries.Theta.JointHarmonicUnique;
 
Lib.DiscreteSeries.Theta.JointHarmonicExists--> Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance;
Lib.DiscreteSeries.Theta.JointHarmonicExists--> Lib.DiscreteSeries.Theta.JointHarmonicUnique;
 
Lib.DiscreteSeries.Theta.JointHarmonicUnique--> Lib.DiscreteSeries.Theta.FischerDecomposition;
 
Lib.DiscreteSeries.Theta.LocalThetaCorrespondence--> Lib.DiscreteSeries.Theta.HoweArgument;
Lib.DiscreteSeries.Theta.LocalThetaCorrespondence--> Lib.Weil.Fock.OscillatorPair;
Lib.DiscreteSeries.Theta.LocalThetaCorrespondence--> Lib.DiscreteSeries.Rigidity.KernelFixes;
 
Lib.DiscreteSeries.Theta.OscillatorDefs--> Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs;
 
Lib.GaloisRep.BaseChange.BaseChangeEigenchar--> Lib.GaloisRep.BaseChange.WeilDataExtension;
Lib.GaloisRep.BaseChange.BaseChangeEigenchar--> Lib.GaloisRep.BaseChange.ParahoricColumns;
Lib.GaloisRep.BaseChange.BaseChangeEigenchar--> Lib.GaloisRep.BaseChange.BaseChangeLevel;
 
Lib.GaloisRep.BaseChange.BaseChangeLabel--> Lib.GaloisRep.LocalGlobal.ParahoricTypeLabel;
Lib.GaloisRep.BaseChange.BaseChangeLabel--> Lib.GaloisRep.BaseChange.BaseChangeEigenchar;
 
Lib.GaloisRep.BaseChange.BaseChangeLevel--> Lib.GaloisRep.BaseChange.BaseChangeWeight;
 
Lib.GaloisRep.BaseChange.BaseChangePlaces--> Lib.GaloisRep.BaseChange.OrbitClassSum;
Lib.GaloisRep.BaseChange.BaseChangePlaces--> Lib.ClassField.Places.AdeleNorm;
 
Lib.GaloisRep.BaseChange.BaseChangeWeight--> Lib.GaloisRep.BaseChange.TwistedTraceSum;
 
Lib.GaloisRep.BaseChange.OrbitClassSum--> Lib.Adelic.Hecke.ClassMean;
Lib.GaloisRep.BaseChange.OrbitClassSum--> Lib.GaloisRep.Hilbert90.UnitaryHilbert90;
Lib.GaloisRep.BaseChange.OrbitClassSum--> Lib.Adelic.Adeles.LocalComponents;
 
Lib.GaloisRep.BaseChange.ParahoricColumns--> Lib.LocalGL.Iwahori.HeckeCounts;
 
Lib.GaloisRep.BaseChange.TwistedTraceSum--> Lib.GaloisRep.BaseChange.BaseChangePlaces;
Lib.GaloisRep.BaseChange.TwistedTraceSum--> Lib.GaloisRep.LocalGlobal.LocalTranslates;
 
Lib.GaloisRep.BaseChange.UnitaryRoots--> Lib.GaloisRep.BaseChange.BaseChangePlaces;
Lib.GaloisRep.BaseChange.UnitaryRoots--> Lib.Adelic.Landherr.Landherr;
Lib.GaloisRep.BaseChange.UnitaryRoots--> Lib.ClassField.Global.Avatars;
 
Lib.GaloisRep.BaseChange.WeilDataExtension--> Lib.GaloisRep.BaseChange.UnitaryRoots;
 
Lib.GaloisRep.Division.MultiplicityFreeSum--> Lib.GaloisRep.Main.HeckeOperatorOfFunction;
Lib.GaloisRep.Division.MultiplicityFreeSum--> Lib.PadicHodge.Characters.LocalCharacters;
 
Lib.GaloisRep.EvenRank.ThetaLift--> Lib.LocalGL.Tadic.ChainLemma;
Lib.GaloisRep.EvenRank.ThetaLift--> Lib.GaloisRep.LocalGlobal.LocalTranslates;
Lib.GaloisRep.EvenRank.ThetaLift--> Lib.Weil.CompactLift.RallisFormula;
 
Lib.GaloisRep.Hilbert90.TameDescent--> Lib.General.LinearAlgebra.ValuedMatrix;
Lib.GaloisRep.Hilbert90.TameDescent--> Lib.Adelic.Adeles.AdeleIdempotent;
 
Lib.GaloisRep.Hilbert90.UnitaryHilbert90--> Lib.GaloisRep.Hilbert90.TameDescent;
 
Lib.GaloisRep.HodgeTateCocharacter.HodgeTateCocharacter--> Lib.PadicHodge.Crystalline.HodgeTateFrame;
 
Lib.GaloisRep.LocalGlobal.EigencharCompatibility--> Lib.GaloisRep.Main.SphericalAllRanks;
 
Lib.GaloisRep.LocalGlobal.LabelCompatibility--> Lib.GaloisRep.BaseChange.BaseChangeLabel;
Lib.GaloisRep.LocalGlobal.LabelCompatibility--> Lib.GaloisRep.LocalGlobal.EigencharCompatibility;
 
Lib.GaloisRep.LocalGlobal.LocalTranslates--> Lib.LocalGL.Iwahori.SortedExponents;
Lib.GaloisRep.LocalGlobal.LocalTranslates--> Lib.Adelic.CuspForms.FormRepresentation;
 
Lib.GaloisRep.LocalGlobal.ParahoricTypeLabel--> Lib.General.LinearAlgebra.BlockMatrices;
Lib.GaloisRep.LocalGlobal.ParahoricTypeLabel--> Lib.LocalGL.Shintani.ShintaniLifting;
 
Lib.GaloisRep.LocalGlobal.TameExponent--> Lib.ClassField.Local.ArtinMapAtPlace;
Lib.GaloisRep.LocalGlobal.TameExponent--> Lib.LocalGL.Green.GreenTau;
 
Lib.GaloisRep.LocalGlobal.TypeFrobenius--> Lib.GaloisRep.LocalGlobal.EigencharCompatibility;
Lib.GaloisRep.LocalGlobal.TypeFrobenius--> Lib.Adelic.CuspForms.BaseLevel;
 
Lib.GaloisRep.Main.AttachedDefs--> Lib.GaloisRep.Main.LocalEmbedding;
Lib.GaloisRep.Main.AttachedDefs--> Lib.ClassField.Chebotarev.FrobeniusFilter;
Lib.GaloisRep.Main.AttachedDefs--> Lib.GaloisRep.LocalGlobal.LocalTranslates;
 
Lib.GaloisRep.Main.AttachedDeterminant--> Lib.PadicHodge.Characters.LocalCharacters;
Lib.GaloisRep.Main.AttachedDeterminant--> Lib.ClassField.Grunwald.Grunwald;
Lib.GaloisRep.Main.AttachedDeterminant--> Lib.GaloisRep.BaseChange.BaseChangeEigenchar;
Lib.GaloisRep.Main.AttachedDeterminant--> Lib.Weil.DualPair.PairSumNegation;
 
Lib.GaloisRep.Main.AvatarCompatibility--> Lib.GaloisRep.LocalGlobal.TameExponent;
Lib.GaloisRep.Main.AvatarCompatibility--> Lib.GaloisRep.Main.SeedRepresentation;
Lib.GaloisRep.Main.AvatarCompatibility--> Lib.GaloisRep.Main.AttachedDeterminant;
 
Lib.GaloisRep.Main.HeckeOperatorOfFunction--> Lib.Shimura.IntegralModel.NeatLevel;
 
Lib.GaloisRep.Main.LocalEmbedding--> Lib.ClassField.Places.PadicDecomposition;
Lib.GaloisRep.Main.LocalEmbedding--> Lib.PadicHodge.Crystalline.Defs;
Lib.GaloisRep.Main.LocalEmbedding--> Lib.Weil.Unramified.SphericalHecke;
 
Lib.GaloisRep.Main.SeedRepresentation--> Lib.GaloisRep.Division.MultiplicityFreeSum;
Lib.GaloisRep.Main.SeedRepresentation--> Lib.Shimura.Transfer.PELDataExistence;
Lib.GaloisRep.Main.SeedRepresentation--> Lib.Cohomology.PointClass.GaloisRep;
Lib.GaloisRep.Main.SeedRepresentation--> Lib.Shimura.IntegralModel.ModelExistence;
Lib.GaloisRep.Main.SeedRepresentation--> Lib.GaloisRep.HodgeTateCocharacter.HodgeTateCocharacter;
 
Lib.GaloisRep.Main.SphericalAllRanks--> Lib.GaloisRep.Main.AvatarCompatibility;
Lib.GaloisRep.Main.SphericalAllRanks--> Lib.GaloisRep.EvenRank.ThetaLift;
 
Lib.GaloisRep.Main.SplitPlaceCount--> Lib.Shimura.HeckeTower.WildType;
Lib.GaloisRep.Main.SplitPlaceCount--> Lib.GaloisRep.Main.AttachedDefs;
 
Lib.GaloisRep.Pseudocharacter.FibreSum--> Lib.GaloisRep.Pseudocharacter.SemisimpleReps;
 
Lib.GaloisRep.Pseudocharacter.SemisimpleReps--> Lib.General.LinearAlgebra.CommonEigenvectors;
 
Lib.GaloisRep.WeightCongruence.WeightCongruence--> Lib.Adelic.CuspForms.ClassReps;
Lib.GaloisRep.WeightCongruence.WeightCongruence--> Lib.GaloisRep.Main.SplitPlaceCount;
 
Lib.General.Algebra.AdicRingHomExt--> Lib.General.LinearAlgebra.Base;
 
Lib.General.Algebra.BlockFittingBound--> Lib.General.Algebra.GeneralisedIndex;
Lib.General.Algebra.BlockFittingBound--> Lib.General.Algebra.FittingDuality;
Lib.General.Algebra.BlockFittingBound--> Lib.CM.LocalHeight.IsogenyIntegrality;
 
Lib.General.Algebra.CechDescent--> Lib.General.Algebra.TangentNakayama;
Lib.General.Algebra.CechDescent--> Lib.Cohomology.Hodge.WitnessCocycles;
 
Lib.General.Algebra.DepthBounds--> Lib.General.Algebra.JetChainRule;
 
Lib.General.Algebra.DisjointUnions--> Lib.General.Algebra.CechDescent;
 
Lib.General.Algebra.FaithfulChar--> Lib.LocalGL.Green.GreenTau;
 
Lib.General.Algebra.FittingDuality--> Lib.Adelic.Witt.FrameAction;
 
Lib.General.Algebra.GeneralisedIndex--> Lib.General.Measure.HaarModulus;
 
Lib.General.Algebra.InertResidue--> Lib.Adelic.Adeles.AdeleIdempotent;
Lib.General.Algebra.InertResidue--> Lib.Weil.Construction.GaussSumSign;
 
Lib.General.Algebra.JetChainRule--> Lib.General.Algebra.ZerosCostDegree;
Lib.General.Algebra.JetChainRule--> Lib.CM.Sigma.PadicSeriesDefs;
 
Lib.General.Algebra.JetRename--> Lib.General.Algebra.JetChainRule;
Lib.General.Algebra.JetRename--> Lib.Weil.Fock.EntireTheta;
 
Lib.General.Algebra.LatticeComplement--> Lib.Adelic.Witt.MaximalCompact;
 
Lib.General.Algebra.MultivariateHensel--> Lib.Cohomology.Etale.TestRings;
 
Lib.General.Algebra.RingActions--> Lib.General.LinearAlgebra.CommonEigenvectors;
 
Lib.General.Algebra.SuccessiveApprox--> Lib.General.Algebra.AdicRingHomExt;
 
Lib.General.Algebra.SumOverUnits--> Lib.General.NumberTheory.ClassNumberBound;
 
Lib.General.Algebra.TangentNakayama--> Lib.General.Analysis.ZpowSum;
 
Lib.General.Algebra.TensorCohomology--> Lib.Cohomology.Etale.BijectiveComparisons;
Lib.General.Algebra.TensorCohomology--> Lib.PadicComparison.Descent.ReductionModP;
 
Lib.General.Algebra.ZerosCostDegree--> Lib.General.LinearAlgebra.ColumnLattices;
 
Lib.General.Analysis.FundamentalDomain--> Lib.Adelic.QuotientMeasure.PeriodicMean;
Lib.General.Analysis.FundamentalDomain--> Lib.Adelic.QuotientMeasure.Unimodular;
 
Lib.General.Analysis.HolomorphicIntegral--> Lib.General.Analysis.OstrowskiTaussky;
 
Lib.General.Analysis.OstrowskiTaussky--> Lib.General.LinearAlgebra.Base;
 
Lib.General.Analysis.ZpowSum--> Lib.General.LinearAlgebra.Base;
 
Lib.General.Combinatorics.Average--> Lib.General.Analysis.OstrowskiTaussky;
 
Lib.General.Geometry.ChartedSchemes--> Lib.General.Geometry.ProperAtlas;
Lib.General.Geometry.ChartedSchemes--> Lib.PadicComparison.Descent.AlmostAcyclic;
 
Lib.General.Geometry.ConstantFunctions--> Lib.General.Algebra.TangentNakayama;
Lib.General.Geometry.ConstantFunctions--> Lib.Shimura.AbelianScheme.KernelRing;
 
Lib.General.Geometry.EtaleCharts--> Lib.Cohomology.Etale.GluingWithSupports;
 
Lib.General.Geometry.Lefschetz--> Lib.Shimura.Deformation.DrinfeldLifting;
Lib.General.Geometry.Lefschetz--> Lib.General.Geometry.SmoothnessCriterion;
Lib.General.Geometry.Lefschetz--> Lib.Shimura.TraceFormula.MarkedEqDefinite;
 
Lib.General.Geometry.LocalTerms--> Lib.Cohomology.Etale.Functoriality;
 
Lib.General.Geometry.OpenSubfunctors--> Lib.Cohomology.Hodge.CupProduct;
Lib.General.Geometry.OpenSubfunctors--> Lib.Cohomology.Etale.ClosedClasses;
 
Lib.General.Geometry.PointFunctions--> Lib.General.Geometry.ReducedClosure;
 
Lib.General.Geometry.ProjectiveSpace--> Lib.General.Geometry.PointFunctions;
 
Lib.General.Geometry.ProperAtlas--> Lib.Cohomology.Hodge.HodgeSite;
Lib.General.Geometry.ProperAtlas--> Lib.General.Geometry.ProperSchemes;
 
Lib.General.Geometry.ProperSchemes--> Lib.General.Geometry.ConstantFunctions;
Lib.General.Geometry.ProperSchemes--> Lib.Cohomology.ProperBaseChange.ProperBaseChange;
 
Lib.General.Geometry.ReducedClosure--> Lib.General.LinearAlgebra.Base;
 
Lib.General.Geometry.SeparatingPoints--> Lib.Shimura.Uniformisation.HolomorphicFamily;
 
Lib.General.Geometry.SerreSaturation--> Lib.Shimura.ThetaNormality.NormalGeneration;
Lib.General.Geometry.SerreSaturation--> Lib.Shimura.ThetaGroup.ThetaStructure;
 
Lib.General.Geometry.SmoothnessCriterion--> Lib.General.Geometry.SeparatingPoints;
 
Lib.General.Geometry.TensorPowers--> Lib.General.Geometry.ProjectiveSpace;
 
Lib.General.Groups.ArtinDefs--> Lib.General.Groups.RatModInt;
Lib.General.Groups.ArtinDefs--> Lib.ClassField.HeckeL.EulerProduct;
 
Lib.General.Groups.CentralConvolution--> Lib.LocalGL.Green.LabelIdempotents;
 
Lib.General.Groups.CentralProjections--> Lib.General.Groups.VirtualCharacters;
 
Lib.General.Groups.CompactMean--> Lib.Adelic.Hecke.ClassMean;
 
Lib.General.Groups.CyclicSubrep--> Lib.Adelic.Unitary.CongruenceLevel;
 
Lib.General.Groups.IndexOfProduct--> Lib.CM.Sigma.PadicSeriesDefs;
Lib.General.Groups.IndexOfProduct--> Lib.DiscreteSeries.CuspKernel.BesselSchurBound;
Lib.General.Groups.IndexOfProduct--> Lib.Weil.Periods.DegreeOfT;
 
Lib.General.Groups.IrreducibleCharacters--> Lib.General.Groups.CentralProjections;
 
Lib.General.Groups.RatModInt--> Lib.ClassField.Places.LocalDefs;
 
Lib.General.Groups.ResidualIrreducibility--> Lib.General.NumberTheory.Valuation;
 
Lib.General.Groups.ValuationPair--> Lib.General.LinearAlgebra.Base;
 
Lib.General.Groups.VirtualCharacters--> Lib.General.Combinatorics.Average;
 
Lib.General.LinearAlgebra.AdelicRingDefs--> Lib.General.LinearAlgebra.ExtendColumns;
Lib.General.LinearAlgebra.AdelicRingDefs--> Lib.General.Analysis.ZpowSum;
 
Lib.General.LinearAlgebra.Base--> Mathlib;
Lib.General.LinearAlgebra.Base--> -- erases these simp lemmas for every importer; the lemmas are only named in order to be erased;
 
Lib.General.LinearAlgebra.BlockDiagonalDet--> Lib.DiscreteSeries.FlenstedJensen.PsiBasic;
 
Lib.General.LinearAlgebra.BlockMatrices--> Lib.Weil.Unramified.SphericalHecke;
Lib.General.LinearAlgebra.BlockMatrices--> Lib.Weil.Construction.PairDefs;
 
Lib.General.LinearAlgebra.ColumnLattices--> Lib.General.LinearAlgebra.AdelicRingDefs;
Lib.General.LinearAlgebra.ColumnLattices--> Lib.Adelic.Hecke.HeckeBasic;
 
Lib.General.LinearAlgebra.CommonEigenvectors--> Lib.General.LinearAlgebra.SubmersionZero;
 
Lib.General.LinearAlgebra.ElementOfMatrix--> Lib.Adelic.Unitary.SpaceGram;
 
Lib.General.LinearAlgebra.ExpSurjective--> Lib.General.Analysis.HolomorphicIntegral;
Lib.General.LinearAlgebra.ExpSurjective--> Lib.DiscreteSeries.Haar.HaarMass;
 
Lib.General.LinearAlgebra.ExtendColumns--> Lib.General.Groups.ValuationPair;
 
Lib.General.LinearAlgebra.FramedCoefficient--> Lib.DiscreteSeries.Rigidity.KernelFixes;
 
Lib.General.LinearAlgebra.HaarUnique--> Lib.General.Analysis.OstrowskiTaussky;
 
Lib.General.LinearAlgebra.HuaIntegral--> Lib.General.Groups.ValuationPair;
Lib.General.LinearAlgebra.HuaIntegral--> Lib.General.LinearAlgebra.HaarUnique;
 
Lib.General.LinearAlgebra.PartialDerivComm--> Lib.General.LinearAlgebra.Base;
 
Lib.General.LinearAlgebra.PartnerAlgebra--> Lib.General.Topology.LocalDefs;
Lib.General.LinearAlgebra.PartnerAlgebra--> Lib.Adelic.Witt.SpaceOperations;
 
Lib.General.LinearAlgebra.SmoothMatrices--> Lib.General.LinearAlgebra.CommonEigenvectors;
 
Lib.General.LinearAlgebra.SubmersionZero--> Lib.General.LinearAlgebra.Base;
 
Lib.General.LinearAlgebra.ValuedMatrix--> Lib.General.Groups.ValuationPair;
 
Lib.General.Measure.HaarModulus--> Lib.General.LinearAlgebra.ColumnLattices;
 
Lib.General.Measure.Place--> Lib.General.Measure.HaarModulus;
Lib.General.Measure.Place--> Lib.DiscreteSeries.Bruhat.EichlerMaps;
 
Lib.General.Measure.SubgroupIntegral--> Lib.General.LinearAlgebra.PartialDerivComm;
 
Lib.General.NumberTheory.ClassNumberBound--> Lib.General.NumberTheory.ProcyclicImage;
 
Lib.General.NumberTheory.Embeddings--> Lib.Adelic.Adeles.CoprimeValuation;
 
Lib.General.NumberTheory.FundamentalDomains--> Lib.Shimura.Uniformisation.PeriodLattice;
 
Lib.General.NumberTheory.LocalProduct--> Lib.Adelic.Adeles.AdditiveCharDefs;
Lib.General.NumberTheory.LocalProduct--> Lib.General.Topology.LocalDefs;
 
Lib.General.NumberTheory.ProcyclicImage--> Lib.General.Analysis.OstrowskiTaussky;
 
Lib.General.NumberTheory.QuadField--> Lib.General.Analysis.ZpowSum;
Lib.General.NumberTheory.QuadField--> Lib.General.NumberTheory.Embeddings;
 
Lib.General.NumberTheory.QuadFieldSplitting--> Lib.General.NumberTheory.QuadField;
 
Lib.General.NumberTheory.StableLattice--> Lib.PadicHodge.PeriodRings.CpIntegers;
Lib.General.NumberTheory.StableLattice--> Lib.General.Algebra.FittingDuality;
 
Lib.General.NumberTheory.UpsilonValues--> Lib.ClassField.HeckeCharacter.CharacterDefs;
Lib.General.NumberTheory.UpsilonValues--> Lib.Adelic.Unitary.CongruenceLevel;
 
Lib.General.NumberTheory.Valuation--> Lib.General.NumberTheory.QuadField;
Lib.General.NumberTheory.Valuation--> Lib.ClassField.Places.SelmerDefs;
 
Lib.General.NumberTheory.ZeroSymmetry--> Lib.General.Algebra.SumOverUnits;
 
Lib.General.Topology.LocalDefs--> Lib.Weil.GaussSum.LocalHomUnit;
Lib.General.Topology.LocalDefs--> Lib.Adelic.Witt.FrameAction;
 
Lib.GLn.Branching.Branching--> Lib.GLn.Branching.BranchingVector;
Lib.GLn.Branching.Branching--> Lib.General.LinearAlgebra.ExpSurjective;
 
Lib.GLn.Branching.BranchingVector--> Lib.General.LinearAlgebra.SubmersionZero;
Lib.GLn.Branching.BranchingVector--> Lib.Adelic.Witt.FrameAction;
Lib.GLn.Branching.BranchingVector--> Lib.GLn.SchurModule.Gram;
 
Lib.GLn.Dual.ClassSum--> Lib.GLn.Dual.MixedCartan;
Lib.GLn.Dual.ClassSum--> Lib.General.LinearAlgebra.BlockMatrices;
 
Lib.GLn.Dual.DualWeights--> Lib.Weil.CompactLift.RallisFormula;
Lib.GLn.Dual.DualWeights--> Lib.Cohomology.Etale.TestRings;
 
Lib.GLn.Dual.MixedCartan--> Lib.Adelic.CuspForms.DeltaForms;
Lib.GLn.Dual.MixedCartan--> Lib.GLn.Branching.Branching;
 
Lib.GLn.SchurModule.Bordering--> Lib.GLn.SchurModule.Nabla;
 
Lib.GLn.SchurModule.Gram--> Lib.GLn.SchurModule.Hook;
 
Lib.GLn.SchurModule.Hook--> Lib.GLn.SchurModule.RationalRep;
 
Lib.GLn.SchurModule.Interlacing--> Lib.GLn.SchurModule.Bordering;
 
Lib.GLn.SchurModule.MinorBasis--> Lib.GLn.SchurModule.Interlacing;
 
Lib.GLn.SchurModule.Nabla--> Lib.General.Algebra.ZerosCostDegree;
 
Lib.GLn.SchurModule.RationalRep--> Lib.GLn.SchurModule.SchurMatrix;
 
Lib.GLn.SchurModule.SchurContinuous--> Lib.GLn.Branching.Branching;
 
Lib.GLn.SchurModule.SchurMatrix--> Lib.GLn.SchurModule.MinorBasis;
 
Lib.GLn.SchurModule.SchurOrthogonality--> Lib.GLn.SchurModule.WeightRepBasic;
Lib.GLn.SchurModule.SchurOrthogonality--> Lib.GLn.SchurModule.SchurContinuous;
Lib.GLn.SchurModule.SchurOrthogonality--> Lib.Weil.Construction.DataProduct;
Lib.GLn.SchurModule.SchurOrthogonality--> Lib.DiscreteSeries.Theta.LocalThetaCorrespondence;
 
Lib.GLn.SchurModule.WeightRepBasic--> Lib.Adelic.CuspForms.DeltaForms;
Lib.GLn.SchurModule.WeightRepBasic--> Lib.ClassField.Places.UnramifiedCharacters;
Lib.GLn.SchurModule.WeightRepBasic--> Lib.Adelic.Adeles.RationalPoints;
 
Lib.LocalGL.Green.CuspidalAtScalars--> Lib.LocalGL.Green.CuspidalSupport;
 
Lib.LocalGL.Green.CuspidalFunction--> Lib.LocalGL.Green.InductionMean;
 
Lib.LocalGL.Green.CuspidalInnerProduct--> Lib.LocalGL.Green.CuspidalAtScalars;
 
Lib.LocalGL.Green.CuspidalSupport--> Lib.General.LinearAlgebra.ValuedMatrix;
Lib.LocalGL.Green.CuspidalSupport--> Lib.LocalGL.Green.FrobeniusOrbits;
 
Lib.LocalGL.Green.FrobeniusOrbits--> Lib.LocalGL.Green.CuspidalFunction;
 
Lib.LocalGL.Green.GreenTau--> Lib.LocalGL.Green.CuspidalInnerProduct;
 
Lib.LocalGL.Green.InductionMean--> Lib.LocalGL.Green.MackeyFormula;
 
Lib.LocalGL.Green.LabelDegree--> Lib.General.Algebra.FaithfulChar;
 
Lib.LocalGL.Green.LabelIdempotents--> Lib.LocalGL.Shintani.LabelCharacters;
 
Lib.LocalGL.Green.MackeyFormula--> Lib.General.Groups.IrreducibleCharacters;
 
Lib.LocalGL.Iwahori.ExponentOfLabel--> Lib.LocalGL.Iwahori.SortedExponents;
Lib.LocalGL.Iwahori.ExponentOfLabel--> Lib.LocalGL.Shintani.ShintaniLifting;
 
Lib.LocalGL.Iwahori.HeckeCounts--> Lib.LocalGL.Iwahori.IwahoriInjective;
 
Lib.LocalGL.Iwahori.HeckeOnLineStabiliser--> Lib.GaloisRep.BaseChange.ParahoricColumns;
 
Lib.LocalGL.Iwahori.IwahoriConjugation--> Lib.General.Groups.CyclicSubrep;
 
Lib.LocalGL.Iwahori.IwahoriInjective--> Lib.LocalGL.Iwahori.IwahoriConjugation;
Lib.LocalGL.Iwahori.IwahoriInjective--> Lib.GaloisRep.Main.HeckeOperatorOfFunction;
 
Lib.LocalGL.Iwahori.SortedExponents--> Lib.LocalGL.Iwahori.IwahoriInjective;
 
Lib.LocalGL.Shintani.LabelCharacters--> Lib.Adelic.Witt.SpaceOperations;
Lib.LocalGL.Shintani.LabelCharacters--> Lib.LocalGL.Green.LabelDegree;
 
Lib.LocalGL.Shintani.ShintaniLifting--> Lib.LocalGL.Green.LabelIdempotents;
 
Lib.LocalGL.Tadic.ChainLemma--> Lib.LocalGL.Iwahori.HeckeOnLineStabiliser;
 
Lib.LocalGL.TaylorWiles.AuxPlaceOperators--> Lib.LocalGL.TaylorWiles.HeckeAlgebra;
 
Lib.LocalGL.TaylorWiles.HeckeAlgebra--> Lib.Adelic.CuspForms.BaseLevel;
 
Lib.LocalGL.TraceFormula.ChangingSigns--> Lib.GaloisRep.BaseChange.BaseChangePlaces;
Lib.LocalGL.TraceFormula.ChangingSigns--> Lib.ClassField.Global.CMNorms;
Lib.LocalGL.TraceFormula.ChangingSigns--> Lib.Shimura.IntegralModel.NeatLevel;
 
Lib.LocalGL.TraceFormula.TraceComparison--> Lib.LocalGL.TraceFormula.ChangingSigns;
Lib.LocalGL.TraceFormula.TraceComparison--> Lib.Weil.Periods.FiniteBesselGroup;
Lib.LocalGL.TraceFormula.TraceComparison--> Lib.DiscreteSeries.Character.FormalDegree;
Lib.LocalGL.TraceFormula.TraceComparison--> Lib.Adelic.CuspForms.ReproducingKernel;
 
Lib.PadicComparison.Completion.RootSystems--> Lib.PadicHodge.PeriodRings.BdR;
Lib.PadicComparison.Completion.RootSystems--> Lib.Cohomology.ProperBaseChange.ValuativeDensity;
 
Lib.PadicComparison.Crystalline.CrystallineClasses--> Lib.PadicComparison.ToricTower.CrystallineLines;
 
Lib.PadicComparison.Crystalline.CrystallineEtale--> Lib.General.Geometry.ChartedSchemes;
 
Lib.PadicComparison.Crystalline.CrystallineTests--> Lib.General.Geometry.LocalTerms;
Lib.PadicComparison.Crystalline.CrystallineTests--> Lib.PadicHodge.PeriodRings.Ainf;
 
Lib.PadicComparison.Crystalline.PeriodLifting--> Lib.PadicComparison.Crystalline.TestGenericFibre;
 
Lib.PadicComparison.Crystalline.TestGenericFibre--> Lib.PadicComparison.Completion.RootSystems;
 
Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology--> Lib.PadicComparison.Primitive.PrimitiveComparison;
Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology--> Lib.PadicComparison.HodgeTate.GaloisWeight;
Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology--> Lib.PadicComparison.CrystallineFrobenius.DenseRelation;
Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology--> Lib.PadicHodge.Crystalline.RegularityFrobenius;
Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology--> Lib.PadicComparison.Crystalline.CrystallineClasses;
 
Lib.PadicComparison.CrystallineFrobenius.DenseRelation--> Lib.Shimura.AbelianScheme.Specialisation;
Lib.PadicComparison.CrystallineFrobenius.DenseRelation--> Lib.Cohomology.Etale.EllAdicCohomology;
Lib.PadicComparison.CrystallineFrobenius.DenseRelation--> Lib.Cohomology.ProjectiveLine.NormalizationPullback;
 
Lib.PadicComparison.Descent.AlmostAcyclic--> Lib.PadicComparison.Descent.VDescent;
Lib.PadicComparison.Descent.AlmostAcyclic--> Lib.PadicComparison.Crystalline.PeriodLifting;
 
Lib.PadicComparison.Descent.ReductionModP--> Lib.General.Algebra.MultivariateHensel;
Lib.PadicComparison.Descent.ReductionModP--> Lib.PadicComparison.Crystalline.CrystallineTests;
Lib.PadicComparison.Descent.ReductionModP--> Lib.PadicHodge.PeriodRings.ThetaKernel;
 
Lib.PadicComparison.Descent.TestCover--> Lib.General.Geometry.OpenSubfunctors;
Lib.PadicComparison.Descent.TestCover--> Lib.Cohomology.ProperBaseChange.ValuativeDensity;
 
Lib.PadicComparison.Descent.VDescent--> Lib.Cohomology.Etale.RelativeChains;
Lib.PadicComparison.Descent.VDescent--> Lib.PadicComparison.Descent.TestCover;
 
Lib.PadicComparison.Duality.IntegrationOverLine--> Lib.PadicComparison.Duality.MovingKernel;
 
Lib.PadicComparison.Duality.MovingKernel--> Lib.Cohomology.ProjectiveLine.LineChernClass;
 
Lib.PadicComparison.HodgeTate.GaloisTwist--> Lib.PadicComparison.HodgeTate.HodgeTateMap;
 
Lib.PadicComparison.HodgeTate.GaloisWeight--> Lib.PadicComparison.HodgeTate.GaloisTwist;
 
Lib.PadicComparison.HodgeTate.GenericFibreTests--> Lib.PadicComparison.Crystalline.TestGenericFibre;
 
Lib.PadicComparison.HodgeTate.HodgeTateMap--> Lib.PadicComparison.HodgeTate.HodgeTatePairs;
 
Lib.PadicComparison.HodgeTate.HodgeTatePairs--> Lib.Cohomology.Duality.Contraction;
Lib.PadicComparison.HodgeTate.HodgeTatePairs--> Lib.PadicComparison.HodgeTate.GenericFibreTests;
 
Lib.PadicComparison.HodgeTate.HodgeTateVectors--> Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology;
 
Lib.PadicComparison.Primitive.PrimitiveComparison--> Lib.Cohomology.SmoothBaseChange.SmoothBaseChange;
 
Lib.PadicComparison.Primitive.PrimitivePeriods--> Lib.Cohomology.Etale.EllAdicCohomology;
Lib.PadicComparison.Primitive.PrimitivePeriods--> Lib.PadicComparison.Primitive.TiltedTheory;
 
Lib.PadicComparison.Primitive.TiltedTheory--> Lib.PadicComparison.Descent.AlmostAcyclic;
Lib.PadicComparison.Primitive.TiltedTheory--> Lib.PadicComparison.HodgeTate.HodgeTatePairs;
 
Lib.PadicComparison.ToricTower.CrystallineLines--> Lib.PadicComparison.Crystalline.CrystallineEtale;
 
Lib.PadicHodge.BlochKato.BlochKato--> Lib.PadicHodge.Crystalline.PairingDefs;
 
Lib.PadicHodge.BlochKato.CocycleContinuity--> Lib.PadicHodge.Crystalline.Jumps;
 
Lib.PadicHodge.Characters.LocalCharacters--> Lib.ClassField.Global.Avatars;
Lib.PadicHodge.Characters.LocalCharacters--> Lib.ClassField.HeckeL.AutCharLFunction;
Lib.PadicHodge.Characters.LocalCharacters--> Lib.PadicHodge.Characters.UnramifiedPeriods;
 
Lib.PadicHodge.Characters.UnramifiedPeriods--> Lib.GaloisRep.Pseudocharacter.FibreSum;
Lib.PadicHodge.Characters.UnramifiedPeriods--> Lib.PadicHodge.Crystalline.GoodCriterion;
 
Lib.PadicHodge.Comparison.CrystallineLimit--> Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix;
 
Lib.PadicHodge.Crystalline.Defs--> Lib.PadicHodge.PeriodRings.BdR;
 
Lib.PadicHodge.Crystalline.GoodCriterion--> Lib.PadicHodge.Limit.LocalLimit;
 
Lib.PadicHodge.Crystalline.HodgeTateFrame--> Lib.PadicHodge.WachKisin.HodgeFrame;
 
Lib.PadicHodge.Crystalline.Jumps--> Lib.PadicHodge.Limit.LimitDefs;
 
Lib.PadicHodge.Crystalline.NonUnitalUnits--> Lib.Adelic.Adeles.CoprimeValuation;
 
Lib.PadicHodge.Crystalline.PairingDefs--> Lib.PadicHodge.WachGamma.KisinModuleDefs;
 
Lib.PadicHodge.Crystalline.RegularityFrobenius--> Lib.PadicHodge.WachKisin.KummerChart;
 
Lib.PadicHodge.Herr.GaloisLattices--> Lib.PadicHodge.Limit.HodgeTateProjectors;
 
Lib.PadicHodge.Limit.HodgeTateProjectors--> Lib.PadicHodge.Comparison.CrystallineLimit;
 
Lib.PadicHodge.Limit.LimitDefs--> Lib.PadicHodge.Crystalline.HodgeTateFrame;
 
Lib.PadicHodge.Limit.LocalLimit--> Lib.PadicHodge.Limit.HodgeTateProjectors;
 
Lib.PadicHodge.PeriodRings.Ainf--> Lib.PadicHodge.PeriodRings.CpIntegers;
 
Lib.PadicHodge.PeriodRings.AmaxStructure--> Lib.PadicHodge.PeriodRings.ThetaKernel;
 
Lib.PadicHodge.PeriodRings.BdR--> Lib.ClassField.Places.CyclotomicCharacter;
Lib.PadicHodge.PeriodRings.BdR--> Lib.PadicHodge.PeriodRings.BdRPlus;
 
Lib.PadicHodge.PeriodRings.BdRPlus--> Lib.PadicHodge.PeriodRings.AmaxStructure;
 
Lib.PadicHodge.PeriodRings.CpIntegers--> Lib.General.Algebra.AdicRingHomExt;
Lib.PadicHodge.PeriodRings.CpIntegers--> Lib.General.Algebra.RingActions;
Lib.PadicHodge.PeriodRings.CpIntegers--> Lib.ClassField.Places.ProfiniteGalois;
 
Lib.PadicHodge.PeriodRings.FundamentalKernel--> Lib.PadicHodge.TateSen.DeRhamFiltration;
 
Lib.PadicHodge.PeriodRings.ThetaKernel--> Lib.General.Algebra.SuccessiveApprox;
Lib.PadicHodge.PeriodRings.ThetaKernel--> Lib.PadicHodge.PeriodRings.Ainf;
 
Lib.PadicHodge.TateSen.DeRhamFiltration--> Lib.PadicHodge.TateSen.NearOne;
 
Lib.PadicHodge.TateSen.NearOne--> Lib.ClassField.Places.CyclotomicRamification;
Lib.PadicHodge.TateSen.NearOne--> Lib.PadicHodge.Crystalline.Defs;
 
Lib.PadicHodge.WachGamma.GaloisOnFrames--> Lib.PadicHodge.WachKisin.FrameTheorem;
 
Lib.PadicHodge.WachGamma.KisinModuleDefs--> Lib.PadicHodge.WachKisin.DeRhamValues;
Lib.PadicHodge.WachGamma.KisinModuleDefs--> Lib.PadicHodge.Herr.GaloisLattices;
 
Lib.PadicHodge.WachGamma.Letters--> Lib.PadicHodge.WachGamma.KisinModuleDefs;
 
Lib.PadicHodge.WachKisin.ChartScalars--> Lib.PadicHodge.WachKisin.HodgeFrame;
 
Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix--> Lib.PadicHodge.Crystalline.RegularityFrobenius;
Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix--> Lib.PadicHodge.WachKisin.PeriodMatrixFrame;
Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix--> Lib.PadicHodge.PeriodRings.FundamentalKernel;
Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix--> Lib.PadicHodge.BlochKato.CocycleContinuity;
 
Lib.PadicHodge.WachKisin.DeRhamValues--> Lib.PadicHodge.WachKisin.KummerChart;
 
Lib.PadicHodge.WachKisin.FrameTheorem--> Lib.PadicHodge.WachGamma.Letters;
 
Lib.PadicHodge.WachKisin.HodgeFrame--> Lib.PadicHodge.TateSen.DeRhamFiltration;
 
Lib.PadicHodge.WachKisin.KummerChart--> Lib.General.Groups.ResidualIrreducibility;
Lib.PadicHodge.WachKisin.KummerChart--> Lib.PadicHodge.Crystalline.Jumps;
Lib.PadicHodge.WachKisin.KummerChart--> Lib.PadicHodge.WachKisin.KummerChartExists;
 
Lib.PadicHodge.WachKisin.KummerChartExists--> Lib.PadicHodge.WachKisin.PeriodMatrixBasis;
Lib.PadicHodge.WachKisin.KummerChartExists--> Lib.GaloisRep.Main.LocalEmbedding;
Lib.PadicHodge.WachKisin.KummerChartExists--> Lib.General.NumberTheory.Valuation;
 
Lib.PadicHodge.WachKisin.PeriodMatrixBasis--> Lib.PadicHodge.WachKisin.ChartScalars;
 
Lib.PadicHodge.WachKisin.PeriodMatrixFrame--> Lib.PadicHodge.WachKisin.PeriodMatrixBasis;
 
Lib.Shimura.AbelianScheme.KernelRing--> Lib.General.Geometry.TensorPowers;
 
Lib.Shimura.AbelianScheme.Specialisation--> Lib.General.Geometry.SeparatingPoints;
 
Lib.Shimura.AbelianScheme.TangentCoords--> Lib.Shimura.IntegralModel.GroupBaseChange;
 
Lib.Shimura.AbelianScheme.ThetaFamily--> Lib.Shimura.Uniformisation.PeriodLattice;
Lib.Shimura.AbelianScheme.ThetaFamily--> Lib.Shimura.Uniformisation.UniformisationExists;
 
Lib.Shimura.ComplexTheta.CanonicalMultiplier--> Lib.Shimura.Uniformisation.LieExponential;
 
Lib.Shimura.ComplexTheta.PeriodVanishing--> Lib.SiegelWeil.SingularForms.SingularForms;
Lib.Shimura.ComplexTheta.PeriodVanishing--> Lib.Weil.DualPair.FourierCoefficient;
 
Lib.Shimura.ComplexTheta.ThetaDimension--> Lib.Adelic.Adeles.AdditiveCharDefs;
Lib.Shimura.ComplexTheta.ThetaDimension--> Lib.Shimura.Uniformisation.LieExponential;
Lib.Shimura.ComplexTheta.ThetaDimension--> Lib.General.Analysis.FundamentalDomain;
 
Lib.Shimura.CongruenceRelation.CongruenceStep--> Lib.Shimura.IntegralModel.UniversalPoints;
 
Lib.Shimura.CongruenceRelation.KernelReduction--> Lib.Shimura.ThetaGroup.ComplexComparison;
 
Lib.Shimura.Deformation.DrinfeldLifting--> Lib.Shimura.CongruenceRelation.KernelReduction;
 
Lib.Shimura.Deformation.TangentBound--> Lib.Shimura.Uniformisation.LiftedIsogenies;
 
Lib.Shimura.Eigenspace.EigenQuotient--> Lib.PadicHodge.Comparison.CrystallineLimit;
 
Lib.Shimura.Extension.ArcExtension--> Lib.Shimura.ThetaGroup.ComplexComparison;
 
Lib.Shimura.GoodReduction.ArcReduction--> Lib.Shimura.GoodReduction.PeakContraction;
Lib.Shimura.GoodReduction.ArcReduction--> Lib.Shimura.ThetaModuli.FamilyFromPoints;
 
Lib.Shimura.GoodReduction.GaussUnfolding--> Lib.Shimura.GoodReduction.HermitianAction;
 
Lib.Shimura.GoodReduction.HermitianAction--> Lib.Shimura.GoodReduction.ThetaOrthogonality;
Lib.Shimura.GoodReduction.HermitianAction--> Lib.Shimura.AbelianScheme.ThetaFamily;
 
Lib.Shimura.GoodReduction.PeakContraction--> Lib.Shimura.GoodReduction.GaussUnfolding;
 
Lib.Shimura.GoodReduction.ThetaOrthogonality--> Lib.CM.Sigma.SigmaFunction;
 
Lib.Shimura.HeckeTower.GroupRingOperators--> Lib.Shimura.Uniformisation.Frames;
Lib.Shimura.HeckeTower.GroupRingOperators--> Lib.Weil.Unramified.SphericalHecke;
 
Lib.Shimura.HeckeTower.WildType--> Lib.Shimura.Uniformisation.RiemannFormAdelic;
 
Lib.Shimura.IntegralModel.GroupBaseChange--> Lib.Shimura.Uniformisation.Frames;
Lib.Shimura.IntegralModel.GroupBaseChange--> Lib.Shimura.ThetaModuli.CutOutIdeals;
Lib.Shimura.IntegralModel.GroupBaseChange--> Lib.Shimura.AbelianScheme.KernelRing;
Lib.Shimura.IntegralModel.GroupBaseChange--> Lib.Adelic.Adeles.AdditiveCharBasic;
 
Lib.Shimura.IntegralModel.ModelExistence--> Lib.Shimura.CongruenceRelation.CongruenceStep;
Lib.Shimura.IntegralModel.ModelExistence--> Lib.Shimura.ThetaModuli.UniversalFamily;
 
Lib.Shimura.IntegralModel.NeatLevel--> Lib.General.NumberTheory.QuadFieldSplitting;
Lib.Shimura.IntegralModel.NeatLevel--> Lib.Adelic.Adeles.OneSidedPoisson;
Lib.Shimura.IntegralModel.NeatLevel--> Lib.Adelic.Adeles.NormAbsValue;
Lib.Shimura.IntegralModel.NeatLevel--> Lib.Shimura.TraceFormula.TraceFormula;
Lib.Shimura.IntegralModel.NeatLevel--> Lib.Adelic.Reduction.MahlerForms;
 
Lib.Shimura.IntegralModel.UniversalPoints--> Lib.General.Geometry.Lefschetz;
Lib.Shimura.IntegralModel.UniversalPoints--> Lib.Shimura.ThetaGroup.RigidFibres;
Lib.Shimura.IntegralModel.UniversalPoints--> Lib.Shimura.Uniformisation.BallModel;
 
Lib.Shimura.ThetaGroup.ComplexComparison--> Lib.Shimura.Uniformisation.ThetaCoords;
 
Lib.Shimura.ThetaGroup.RigidFibres--> Lib.Shimura.Uniformisation.LiftedIsogenies;
 
Lib.Shimura.ThetaGroup.SectionLifts--> Lib.Cohomology.Etale.TestRings;
Lib.Shimura.ThetaGroup.SectionLifts--> Lib.General.Geometry.ConstantFunctions;
Lib.Shimura.ThetaGroup.SectionLifts--> Lib.Shimura.IntegralModel.GroupBaseChange;
 
Lib.Shimura.ThetaGroup.ThetaStructure--> Lib.Shimura.AbelianScheme.Specialisation;
Lib.Shimura.ThetaGroup.ThetaStructure--> Lib.Shimura.ThetaGroup.SectionLifts;
 
Lib.Shimura.ThetaModuli.CutOutIdeals--> Lib.General.LinearAlgebra.CommonEigenvectors;
 
Lib.Shimura.ThetaModuli.FamilyFromPoints--> Lib.Shimura.Uniformisation.ModelAlongArc;
 
Lib.Shimura.ThetaModuli.FlatClosure--> Lib.Shimura.Uniformisation.UniformisationExists;
 
Lib.Shimura.ThetaModuli.ThetaTorus--> Lib.Shimura.ThetaNormality.NormalGeneration;
Lib.Shimura.ThetaModuli.ThetaTorus--> Lib.Shimura.Uniformisation.RiemannFormAdelic;
 
Lib.Shimura.ThetaModuli.UniversalFamily--> Lib.Shimura.IntegralModel.UniversalPoints;
Lib.Shimura.ThetaModuli.UniversalFamily--> Lib.Shimura.GoodReduction.ArcReduction;
Lib.Shimura.ThetaModuli.UniversalFamily--> Lib.Shimura.Deformation.TangentBound;
 
Lib.Shimura.ThetaNormality.NormalGeneration--> Lib.General.Geometry.ReducedClosure;
Lib.Shimura.ThetaNormality.NormalGeneration--> Lib.Shimura.GoodReduction.ThetaOrthogonality;
 
Lib.Shimura.ThetaNormality.RiemannRelation--> Lib.Shimura.ThetaModuli.FlatClosure;
Lib.Shimura.ThetaNormality.RiemannRelation--> Lib.Shimura.ThetaModuli.ThetaTorus;
 
Lib.Shimura.TraceFormula.DefiniteTrace--> Lib.Shimura.Transfer.MarkedPairs;
 
Lib.Shimura.TraceFormula.MarkedEqDefinite--> Lib.Shimura.HeckeTower.WildType;
Lib.Shimura.TraceFormula.MarkedEqDefinite--> Lib.Shimura.Transfer.MarkedPairs;
 
Lib.Shimura.TraceFormula.TraceFormula--> Lib.Shimura.HeckeTower.GroupRingOperators;
 
Lib.Shimura.Transfer.MarkedPairs--> Lib.GaloisRep.Pseudocharacter.FibreSum;
Lib.Shimura.Transfer.MarkedPairs--> Lib.LocalGL.TraceFormula.ChangingSigns;
 
Lib.Shimura.Transfer.PELDataExistence--> Lib.General.Geometry.Lefschetz;
Lib.Shimura.Transfer.PELDataExistence--> Lib.LocalGL.Iwahori.ExponentOfLabel;
Lib.Shimura.Transfer.PELDataExistence--> Lib.GaloisRep.Main.SplitPlaceCount;
Lib.Shimura.Transfer.PELDataExistence--> Lib.DiscreteSeries.Character.WeylTrace;
 
Lib.Shimura.Uniformisation.AppellHumbert--> Lib.Shimura.AbelianScheme.ThetaFamily;
Lib.Shimura.Uniformisation.AppellHumbert--> Lib.General.Geometry.SerreSaturation;
 
Lib.Shimura.Uniformisation.BallModel--> Lib.Shimura.Transfer.MarkedPairs;
Lib.Shimura.Uniformisation.BallModel--> Lib.Shimura.Uniformisation.ModelAlongArc;
 
Lib.Shimura.Uniformisation.Frames--> Lib.Adelic.Adeles.AdeleIdempotent;
Lib.Shimura.Uniformisation.Frames--> Lib.General.LinearAlgebra.ValuedMatrix;
 
Lib.Shimura.Uniformisation.HolomorphicFamily--> Lib.Shimura.ComplexTheta.CanonicalMultiplier;
Lib.Shimura.Uniformisation.HolomorphicFamily--> Lib.Shimura.AbelianScheme.TangentCoords;
 
Lib.Shimura.Uniformisation.LieExponential--> Lib.General.Analysis.HolomorphicIntegral;
 
Lib.Shimura.Uniformisation.LiftedIsogenies--> Lib.Shimura.Deformation.DrinfeldLifting;
Lib.Shimura.Uniformisation.LiftedIsogenies--> Lib.Shimura.Uniformisation.ModelAlongArc;
 
Lib.Shimura.Uniformisation.ModelAlongArc--> Lib.Shimura.Uniformisation.AppellHumbert;
Lib.Shimura.Uniformisation.ModelAlongArc--> Lib.Shimura.ThetaNormality.RiemannRelation;
Lib.Shimura.Uniformisation.ModelAlongArc--> Lib.Shimura.Extension.ArcExtension;
 
Lib.Shimura.Uniformisation.ModuliPoint--> Lib.Shimura.ComplexTheta.CanonicalMultiplier;
Lib.Shimura.Uniformisation.ModuliPoint--> Lib.Shimura.Uniformisation.Frames;
 
Lib.Shimura.Uniformisation.PeriodLattice--> Lib.Shimura.Uniformisation.ModuliPoint;
Lib.Shimura.Uniformisation.PeriodLattice--> Lib.Adelic.Adeles.MatrixApprox;
Lib.Shimura.Uniformisation.PeriodLattice--> Lib.Adelic.Unitary.SpaceBasic;
 
Lib.Shimura.Uniformisation.RiemannFormAdelic--> Lib.General.Geometry.LocalTerms;
Lib.Shimura.Uniformisation.RiemannFormAdelic--> Lib.Shimura.AbelianScheme.ThetaFamily;
Lib.Shimura.Uniformisation.RiemannFormAdelic--> Lib.Shimura.IntegralModel.NeatLevel;
 
Lib.Shimura.Uniformisation.ThetaCoords--> Lib.Shimura.GoodReduction.ThetaOrthogonality;
Lib.Shimura.Uniformisation.ThetaCoords--> Lib.Shimura.AbelianScheme.ThetaFamily;
 
Lib.Shimura.Uniformisation.UniformisationExists--> Lib.Shimura.ThetaGroup.ThetaStructure;
 
Lib.SiegelWeil.Formula.SiegelSets--> Lib.Weil.Unramified.HeckeTransfer;
Lib.SiegelWeil.Formula.SiegelSets--> Lib.SiegelWeil.Formula.ZeroTermHeight;
 
Lib.SiegelWeil.Formula.SiegelWeilFormula--> Lib.SiegelWeil.Formula.SiegelSets;
Lib.SiegelWeil.Formula.SiegelWeilFormula--> Lib.Weil.MixedModel.EquivariantCoefficients;
 
Lib.SiegelWeil.Formula.ZeroTermHeight--> Lib.Weil.DualPair.ThetaIntegralLaws;
 
Lib.SiegelWeil.Mass.MassRatio--> Lib.SiegelWeil.OneVector.OneVector;
 
Lib.SiegelWeil.Mass.TorusMajorant--> Lib.Adelic.Adeles.OneSidedPoisson;
Lib.SiegelWeil.Mass.TorusMajorant--> Lib.General.Algebra.LatticeComplement;
Lib.SiegelWeil.Mass.TorusMajorant--> Lib.Weil.Construction.FiniteVacuum;
 
Lib.SiegelWeil.OneVector.OneVector--> Lib.Analytic.Landau.PolarLandau;
Lib.SiegelWeil.OneVector.OneVector--> Lib.SiegelWeil.Formula.SiegelWeilFormula;
 
Lib.SiegelWeil.RallisInner.SharpData--> Lib.General.Groups.IndexOfProduct;
Lib.SiegelWeil.RallisInner.SharpData--> Lib.Weil.DualPair.Flip;
Lib.SiegelWeil.RallisInner.SharpData--> Lib.Weil.Lift.Staircase;
Lib.SiegelWeil.RallisInner.SharpData--> Lib.SiegelWeil.Formula.SiegelWeilFormula;
 
Lib.SiegelWeil.SingularForms.AdaptedHom--> Lib.SiegelWeil.Mass.TorusMajorant;
Lib.SiegelWeil.SingularForms.AdaptedHom--> Lib.Weil.DualPair.PairSplitting;
 
Lib.SiegelWeil.SingularForms.SingularForms--> Lib.Weil.DualPair.PairSumNegation;
Lib.SiegelWeil.SingularForms.SingularForms--> Lib.SiegelWeil.SingularForms.AdaptedHom;
 
Lib.SiegelWeil.StrongApproximation.EqualRankConstant--> Lib.SiegelWeil.SingularForms.SingularForms;
 
Lib.SiegelWeil.Tower.ConstantTerm--> Lib.Weil.DualPair.ThetaIntegralLaws;
 
Lib.SiegelWeil.Tower.LargeSideConstantTerm--> Lib.SiegelWeil.Tower.LineGaussSum;
Lib.SiegelWeil.Tower.LargeSideConstantTerm--> Lib.SiegelWeil.Tower.ConstantTerm;
 
Lib.SiegelWeil.Tower.LineGaussSum--> Lib.Weil.MixedModel.EquivariantCoefficients;
 
Lib.Weil.CompactLift.BranchingPeriod--> Lib.General.Algebra.JetRename;
Lib.Weil.CompactLift.BranchingPeriod--> Lib.Adelic.CuspForms.AlgebraicForms;
Lib.Weil.CompactLift.BranchingPeriod--> Lib.Weil.DualPair.DatumLevel;
 
Lib.Weil.CompactLift.RallisFormula--> Lib.Shimura.IntegralModel.NeatLevel;
Lib.Weil.CompactLift.RallisFormula--> Lib.LocalGL.Green.LabelIdempotents;
Lib.Weil.CompactLift.RallisFormula--> Lib.CM.FormalGroup.FormalHeight;
Lib.Weil.CompactLift.RallisFormula--> Lib.Weil.Periods.BesselIntegral;
Lib.Weil.CompactLift.RallisFormula--> Lib.SiegelWeil.RallisInner.SharpData;
Lib.Weil.CompactLift.RallisFormula--> Lib.SiegelWeil.Mass.MassRatio;
 
Lib.Weil.Construction.AdelicHeisenberg--> Lib.General.NumberTheory.UpsilonValues;
Lib.Weil.Construction.AdelicHeisenberg--> Lib.Adelic.Adeles.AdeleSelfDual;
Lib.Weil.Construction.AdelicHeisenberg--> Lib.General.LinearAlgebra.ElementOfMatrix;
 
Lib.Weil.Construction.ConjugateJetDefs--> Lib.Weil.MixedModel.NameWeilAction;
 
Lib.Weil.Construction.DataProduct--> Lib.GLn.SchurModule.RationalRep;
Lib.Weil.Construction.DataProduct--> Lib.Weil.Construction.PairDefs;
 
Lib.Weil.Construction.FiniteHeisenberg--> Lib.Weil.Construction.AdelicHeisenberg;
 
Lib.Weil.Construction.FiniteMultiplier--> Lib.Weil.Unramified.HeckeGL;
Lib.Weil.Construction.FiniteMultiplier--> Lib.Adelic.Witt.SpaceOperations;
Lib.Weil.Construction.FiniteMultiplier--> Lib.Weil.Construction.FiniteVacuum;
 
Lib.Weil.Construction.FinitePart--> Lib.Weil.Fock.EntireTheta;
 
Lib.Weil.Construction.FiniteVacuum--> Lib.Weil.Construction.FiniteHeisenberg;
 
Lib.Weil.Construction.FockThetaFunctions--> Lib.Shimura.GoodReduction.ThetaOrthogonality;
Lib.Weil.Construction.FockThetaFunctions--> Lib.Shimura.Uniformisation.PeriodLattice;
Lib.Weil.Construction.FockThetaFunctions--> Lib.Weil.Construction.ConjugateJetDefs;
 
Lib.Weil.Construction.GaussSumSign--> Lib.Adelic.Unitary.SpaceGram;
 
Lib.Weil.Construction.Model--> Lib.Weil.Construction.SubmoduleNormedSpace;
Lib.Weil.Construction.Model--> Lib.General.LinearAlgebra.HaarUnique;
 
Lib.Weil.Construction.OrthogonalSum--> Lib.Weil.Construction.WeilOperators;
 
Lib.Weil.Construction.PairDefs--> Lib.DiscreteSeries.Theta.OscillatorDefs;
Lib.Weil.Construction.PairDefs--> Lib.Weil.Construction.ThetaFunctional;
 
Lib.Weil.Construction.Projections--> Lib.Weil.Construction.PairDefs;
Lib.Weil.Construction.Projections--> Lib.Weil.Fock.FockHarmonicCoeff;
 
Lib.Weil.Construction.SubmoduleNormedSpace--> Lib.General.Groups.ValuationPair;
 
Lib.Weil.Construction.ThetaFunctional--> Lib.Weil.Construction.FiniteMultiplier;
Lib.Weil.Construction.ThetaFunctional--> Lib.Adelic.Unitary.SpaceBasic;
Lib.Weil.Construction.ThetaFunctional--> Lib.Weil.MixedModel.AdelicSum;
 
Lib.Weil.Construction.WeilOperators--> Lib.Weil.Construction.Model;
 
Lib.Weil.DualPair.DatumLevel--> Lib.General.LinearAlgebra.BlockMatrices;
Lib.Weil.DualPair.DatumLevel--> Lib.Weil.DualPair.PairReal;
 
Lib.Weil.DualPair.DescentsVanishDef--> Lib.Weil.DualPair.Lift;
Lib.Weil.DualPair.DescentsVanishDef--> Lib.Weil.DualPair.PairReal;
 
Lib.Weil.DualPair.Flip--> Lib.Weil.DualPair.PairSumNegation;
 
Lib.Weil.DualPair.FourierCoefficient--> Lib.SiegelWeil.SingularForms.AdaptedHom;
Lib.Weil.DualPair.FourierCoefficient--> Lib.Weil.DualPair.KernelDecay;
 
Lib.Weil.DualPair.KernelDecay--> Lib.Weil.DualPair.DescentsVanishDef;
 
Lib.Weil.DualPair.Kronecker--> Lib.General.LinearAlgebra.ExtendColumns;
 
Lib.Weil.DualPair.Lift--> Lib.Adelic.CuspForms.Petersson;
 
Lib.Weil.DualPair.ModularDataDecay--> Lib.Weil.DualPair.KernelDecay;
 
Lib.Weil.DualPair.PairReal--> Lib.Weil.MixedModel.NameModulus;
Lib.Weil.DualPair.PairReal--> Lib.Adelic.CuspForms.Petersson;
Lib.Weil.DualPair.PairReal--> Lib.Weil.DualPair.PairSplitting;
 
Lib.Weil.DualPair.PairSplitting--> Lib.Adelic.Landherr.WeakApprox;
Lib.Weil.DualPair.PairSplitting--> Lib.Weil.Fock.OscillatorPair;
Lib.Weil.DualPair.PairSplitting--> Lib.Weil.MixedModel.AdaptedSplitting;
 
Lib.Weil.DualPair.PairSumNegation--> Lib.Weil.DualPair.PairSplitting;
 
Lib.Weil.DualPair.ThetaIntegralLaws--> Lib.Weil.DualPair.TwoLineTerms;
Lib.Weil.DualPair.ThetaIntegralLaws--> Lib.Weil.DualPair.FourierCoefficient;
 
Lib.Weil.DualPair.TwoEdgesOnePair--> Lib.Weil.DualPair.Flip;
Lib.Weil.DualPair.TwoEdgesOnePair--> Lib.Weil.Periods.BesselIntegral;
 
Lib.Weil.DualPair.TwoLineTerms--> Lib.ClassField.HeckeCharacter.LocalCharacters;
Lib.Weil.DualPair.TwoLineTerms--> Lib.Weil.DualPair.PairSumNegation;
 
Lib.Weil.Fock.EntireTheta--> Lib.Weil.Fock.RealData;
Lib.Weil.Fock.EntireTheta--> Lib.Weil.Construction.DataProduct;
 
Lib.Weil.Fock.FockAction--> Lib.General.Measure.HaarModulus;
Lib.Weil.Fock.FockAction--> Lib.Weil.Construction.OrthogonalSum;
Lib.Weil.Fock.FockAction--> Lib.Weil.Fock.FockVacuum;
 
Lib.Weil.Fock.FockHarmonicCoeff--> Lib.GLn.SchurModule.Nabla;
Lib.Weil.Fock.FockHarmonicCoeff--> Lib.DiscreteSeries.CuspKernel.CircleMean;
Lib.Weil.Fock.FockHarmonicCoeff--> Lib.DiscreteSeries.Theta.OscillatorDefs;
Lib.Weil.Fock.FockHarmonicCoeff--> Lib.Weil.Fock.MixedFockModel;
 
Lib.Weil.Fock.FockTensor--> Lib.General.Analysis.HolomorphicIntegral;
Lib.Weil.Fock.FockTensor--> Lib.Weil.Fock.FockAction;
 
Lib.Weil.Fock.FockVacuum--> Lib.DiscreteSeries.Haar.UnitaryNorm;
 
Lib.Weil.Fock.MixedFockModel--> Lib.Weil.Fock.FockTensor;
 
Lib.Weil.Fock.OscillatorPair--> Lib.Weil.Fock.FockHarmonicCoeff;
Lib.Weil.Fock.OscillatorPair--> Lib.Weil.DualPair.Kronecker;
Lib.Weil.Fock.OscillatorPair--> Lib.DiscreteSeries.Rigidity.AnalyticVectors;
 
Lib.Weil.Fock.RealData--> Lib.Weil.Construction.Projections;
 
Lib.Weil.Fock.ReproducingFormula--> Lib.Cohomology.Etale.TestRings;
Lib.Weil.Fock.ReproducingFormula--> Lib.GaloisRep.EvenRank.ThetaLift;
 
Lib.Weil.GaussSum.LocalHomUnit--> Lib.General.LinearAlgebra.AdelicRingDefs;
 
Lib.Weil.GaussSum.ShearInvariance--> Lib.General.LinearAlgebra.PartnerAlgebra;
 
Lib.Weil.Lift.Arrow--> Lib.Weil.DualPair.DatumLevel;
Lib.Weil.Lift.Arrow--> Lib.Weil.Lift.Edge;
 
Lib.Weil.Lift.Edge--> Lib.DiscreteSeries.Theta.JointHarmonicExists;
Lib.Weil.Lift.Edge--> Lib.DiscreteSeries.Theta.LocalThetaCorrespondence;
Lib.Weil.Lift.Edge--> Lib.Weil.DualPair.FourierCoefficient;
Lib.Weil.Lift.Edge--> Lib.Adelic.CuspForms.ReproducingKernel;
 
Lib.Weil.Lift.Staircase--> Lib.Weil.Lift.Edge;
Lib.Weil.Lift.Staircase--> Lib.ClassField.HeckeCharacter.LevelModulus;
 
Lib.Weil.MixedModel.AdaptedSplitting--> Lib.Adelic.Landherr.Landherr;
Lib.Weil.MixedModel.AdaptedSplitting--> Lib.Weil.MixedModel.HyperbolicSplitting;
 
Lib.Weil.MixedModel.AdelicSum--> Lib.Weil.Construction.FiniteVacuum;
Lib.Weil.MixedModel.AdelicSum--> Lib.Weil.Fock.FockTensor;
 
Lib.Weil.MixedModel.EquivariantCoefficients--> Lib.SiegelWeil.StrongApproximation.EqualRankConstant;
Lib.Weil.MixedModel.EquivariantCoefficients--> Lib.Weil.DualPair.ThetaIntegralLaws;
 
Lib.Weil.MixedModel.HyperbolicSpace--> Lib.Weil.Construction.ThetaFunctional;
 
Lib.Weil.MixedModel.HyperbolicSplitting--> Lib.Weil.MixedModel.ZeroTermLaw;
 
Lib.Weil.MixedModel.MixedModelIntegrable--> Lib.Weil.MixedModel.ZeroTerm;
 
Lib.Weil.MixedModel.NameModulus--> Lib.Weil.MixedModel.Names;
Lib.Weil.MixedModel.NameModulus--> Lib.General.Algebra.LatticeComplement;
 
Lib.Weil.MixedModel.Names--> Lib.Weil.Construction.Projections;
 
Lib.Weil.MixedModel.NameWeilAction--> Lib.Weil.MixedModel.Names;
Lib.Weil.MixedModel.NameWeilAction--> Lib.Weil.Construction.FinitePart;
 
Lib.Weil.MixedModel.RapidSections--> Lib.General.LinearAlgebra.SmoothMatrices;
Lib.Weil.MixedModel.RapidSections--> Lib.Weil.Fock.MixedFockModel;
 
Lib.Weil.MixedModel.ZeroTerm--> Lib.Weil.MixedModel.HyperbolicSpace;
Lib.Weil.MixedModel.ZeroTerm--> Lib.Weil.MixedModel.NameWeilAction;
 
Lib.Weil.MixedModel.ZeroTermLaw--> Lib.Weil.MixedModel.MixedModelIntegrable;
 
Lib.Weil.Periods.BesselIntegral--> Lib.Weil.Periods.DegreeOfT;
Lib.Weil.Periods.BesselIntegral--> Lib.Weil.CompactLift.BranchingPeriod;
 
Lib.Weil.Periods.DegreeAndUnipotent--> Lib.Adelic.Unitary.SpaceBasic;
 
Lib.Weil.Periods.DegreeOfT--> Lib.Weil.Periods.FiniteBesselGroup;
 
Lib.Weil.Periods.FiniteBesselGroup--> Lib.General.NumberTheory.UpsilonValues;
Lib.Weil.Periods.FiniteBesselGroup--> Lib.Weil.Periods.DegreeAndUnipotent;
 
Lib.Weil.Periods.UnfoldingStep--> Lib.Weil.DualPair.TwoEdgesOnePair;
 
Lib.Weil.Unramified.HeckeGL--> Lib.Adelic.Unitary.CongruenceLevel;
Lib.Weil.Unramified.HeckeGL--> Lib.Adelic.Adeles.AdelicModulus;
 
Lib.Weil.Unramified.HeckeTransfer--> Lib.Weil.Unramified.UniformiserScalar;
Lib.Weil.Unramified.HeckeTransfer--> Lib.Weil.DualPair.PairSumNegation;
Lib.Weil.Unramified.HeckeTransfer--> Lib.Weil.Lift.Arrow;
 
Lib.Weil.Unramified.SphericalHecke--> Lib.General.LinearAlgebra.CommonEigenvectors;
Lib.Weil.Unramified.SphericalHecke--> Lib.Weil.Unramified.HeckeGL;
 
Lib.Weil.Unramified.UniformiserScalar--> Lib.ClassField.HeckeL.AutCharLFunction;
 
Main--> New.Main;
 
New.Columns.ChainValuation--> New.Trace.GoodIdempotent;
New.Columns.ChainValuation--> New.Columns.JetExponentBound;
New.Columns.ChainValuation--> New.Rows.MemberKernels;
 
New.Columns.ColumnDefs--> New.Curve.DepthPairs;
New.Columns.ColumnDefs--> New.Exchange.LValueRatio;
New.Columns.ColumnDefs--> New.Seesaw.NamesAtSplitLevel;
New.Columns.ColumnDefs--> New.Curve.IntegralVacuum;
New.Columns.ColumnDefs--> New.Data.ChosenPlaceLevels;
 
New.Columns.JetExponentBound--> New.Exchange.CrudeModularData;
 
New.Columns.LocalStatement--> New.Columns.SizeEstimates;
New.Columns.LocalStatement--> New.Columns.MarkedPrimeType;
 
New.Columns.MarkedPrimeType--> New.Columns.TwistedHeckeType;
 
New.Columns.SizeEstimates--> New.Core.ClassCountBound;
New.Columns.SizeEstimates--> New.Columns.ColumnDefs;
 
New.Columns.TwistedHeckeType--> New.TwistedHecke.ElementaryDivisors;
New.Columns.TwistedHeckeType--> New.Seesaw.LiftCharacters;
 
New.Core.ClassCountBound--> Lib.Adelic.CuspForms.ClassReps;
New.Core.ClassCountBound--> New.Filling.BoxPartition;
 
New.Core.ModuleIndex--> Lib.Adelic.Witt.FrameAction;
 
New.Curve.ConjugateGenerator--> New.Curve.ThetaProducts;
New.Curve.ConjugateGenerator--> New.Curve.FrameSections;
 
New.Curve.ConjugatesOfJets--> New.Curve.IntegralVacuum;
New.Curve.ConjugatesOfJets--> Lib.Cohomology.Etale.TestRings;
New.Curve.ConjugatesOfJets--> Lib.CM.Reciprocity.SemilinearWeilLaw;
 
New.Curve.DepthPairs--> New.Data.Weights;
New.Curve.DepthPairs--> New.Curve.LiveSum;
 
New.Curve.FormalParameter--> Lib.General.Algebra.DepthBounds;
New.Curve.FormalParameter--> Lib.CM.FormalGroup.FormalHeight;
 
New.Curve.FrameSections--> New.Curve.TightFrameExists;
 
New.Curve.IntegralVacuum--> New.Curve.LiveSum;
New.Curve.IntegralVacuum--> New.Seesaw.AdmissibleComb;
New.Curve.IntegralVacuum--> New.Rows.StackedDeterminants;
 
New.Curve.JetDivisibility--> New.Core.ModuleIndex;
New.Curve.JetDivisibility--> New.Curve.LiveSum;
 
New.Curve.KatzDivisibility--> Lib.CM.LocalHeight.EulerAdditionFormula;
New.Curve.KatzDivisibility--> New.Curve.FormalParameter;
 
New.Curve.LiveSum--> New.Data.AdmissibleData;
 
New.Curve.PeriodDefs--> New.Data.WeilDataOfE;
New.Curve.PeriodDefs--> Lib.ClassField.HeckeL.AutCharLFunction;
New.Curve.PeriodDefs--> Lib.CM.FormalGroup.FormalHeight;
New.Curve.PeriodDefs--> Lib.Weil.Construction.FockThetaFunctions;
 
New.Curve.ThetaProducts--> New.Curve.FormalParameter;
New.Curve.ThetaProducts--> New.Curve.PeriodDefs;
 
New.Curve.TightFrameExists--> New.Curve.PeriodDefs;
 
New.Data.AdmissibleData--> New.Curve.ConjugateGenerator;
 
New.Data.ChosenPlaceLevels--> Lib.Shimura.IntegralModel.NeatLevel;
New.Data.ChosenPlaceLevels--> New.Seesaw.IndexTypes;
New.Data.ChosenPlaceLevels--> Lib.SiegelWeil.Formula.SiegelWeilFormula;
 
New.Data.DataExist--> New.Endgame.OneSidedCriterion;
New.Data.DataExist--> New.Seesaw.IndexTypes;
 
New.Data.Different--> Lib.ClassField.Places.CyclotomicCharacter;
New.Data.Different--> New.Endgame.PrimeError;
 
New.Data.Magnitudes--> New.Data.AdmissibleData;
 
New.Data.Weights--> New.Data.Magnitudes;
 
New.Data.WeilDataOfE--> New.Data.Different;
New.Data.WeilDataOfE--> Lib.ClassField.HeckeCharacter.SplittingCharExists;
 
New.DiscreteSeries.BesselExistence--> Lib.General.Algebra.ZerosCostDegree;
New.DiscreteSeries.BesselExistence--> New.RealPlace.BesselOrthonormal;
New.DiscreteSeries.BesselExistence--> New.DiscreteSeries.TwoFactorSetup;
 
New.DiscreteSeries.GaussianShape--> New.DiscreteSeries.MinorExpansion;
New.DiscreteSeries.GaussianShape--> Lib.DiscreteSeries.FlenstedJensen.TailBounds;
 
New.DiscreteSeries.MinorExpansion--> Lib.General.LinearAlgebra.FramedCoefficient;
 
New.DiscreteSeries.RestrictionLemma--> New.DiscreteSeries.TwoFactorSetup;
New.DiscreteSeries.RestrictionLemma--> Lib.Weil.DualPair.ModularDataDecay;
 
New.DiscreteSeries.TwoFactorSetup--> New.DiscreteSeries.GaussianShape;
 
New.Endgame.LongForms--> New.Exchange.CrudeRows;
New.Endgame.LongForms--> New.Endgame.ShortAndEnough;
New.Endgame.LongForms--> New.Selmer.FitTwistsExist;
New.Endgame.LongForms--> New.Rows.LiftVolumeHeight;
 
New.Endgame.OneSidedCriterion--> New.Endgame.PrimeError;
New.Endgame.OneSidedCriterion--> Lib.Analytic.QuadraticTwist.ZeroFreeTwist;
 
New.Endgame.PrimeError--> Lib.Analytic.Landau.PolarLandau;
 
New.Endgame.ShortAndEnough--> New.Columns.LocalStatement;
New.Endgame.ShortAndEnough--> New.Rows.RowVolume;
New.Endgame.ShortAndEnough--> New.Seesaw.SeesawTheorem;
 
New.Exchange.AlgebraicPartConjugates--> New.Exchange.TriangleLevelExponent;
 
New.Exchange.AlgebraicPartDefs--> New.Forms.AuxiliaryPair;
New.Exchange.AlgebraicPartDefs--> New.Trace.GoodIdempotent;
 
New.Exchange.BlockPartners--> Lib.Weil.GaussSum.ShearInvariance;
 
New.Exchange.ChainNorms--> New.Exchange.TriangleArrows;
 
New.Exchange.CharacterLiftNorm--> Lib.Weil.CompactLift.RallisFormula;
New.Exchange.CharacterLiftNorm--> New.Seesaw.GradingsOfY;
New.Exchange.CharacterLiftNorm--> New.Selmer.FitTwists;
 
New.Exchange.CostOfSquares--> New.Exchange.TriangleNorms;
New.Exchange.CostOfSquares--> New.SiegelWeil.DescentsVanishPlanes;
New.Exchange.CostOfSquares--> New.Exchange.TriangleLevelExponent;
 
New.Exchange.CrudeModularData--> New.Curve.ConjugatesOfJets;
New.Exchange.CrudeModularData--> New.Columns.ColumnDefs;
 
New.Exchange.CrudeRows--> New.Exchange.RowsReached;
New.Exchange.CrudeRows--> New.Exchange.GridFirstColumns;
 
New.Exchange.DeterminantVectors--> Lib.Weil.MixedModel.EquivariantCoefficients;
 
New.Exchange.EqualRankValue--> Lib.Weil.DualPair.Flip;
New.Exchange.EqualRankValue--> New.Exchange.SquareLawFourier;
New.Exchange.EqualRankValue--> New.Exchange.RealPair;
 
New.Exchange.ExchangeDifference--> New.Exchange.StableSpaces;
New.Exchange.ExchangeDifference--> Lib.Weil.DualPair.ThetaIntegralLaws;
 
New.Exchange.ExchangeTheorem--> Lib.ClassField.HeckeCharacter.LevelModulus;
New.Exchange.ExchangeTheorem--> New.Exchange.EqualRankValue;
 
New.Exchange.GridFirstColumns--> New.Exchange.RowLadder;
 
New.Exchange.GridModuli--> New.Selmer.FitTwists;
New.Exchange.GridModuli--> New.Rows.LineCoordinates;
 
New.Exchange.GridMove--> New.Seesaw.PairTensorData;
 
New.Exchange.GridParameters--> New.Seesaw.IndexTypes;
New.Exchange.GridParameters--> Lib.Weil.Lift.Edge;
 
New.Exchange.LowRankIdentity--> Lib.SiegelWeil.Tower.LargeSideConstantTerm;
New.Exchange.LowRankIdentity--> New.Exchange.StandardCoefficients;
New.Exchange.LowRankIdentity--> New.Exchange.NonnegativeVanishing;
 
New.Exchange.LValueRatio--> New.Seesaw.IndexTypes;
 
New.Exchange.NonnegativeVanishing--> Lib.Weil.MixedModel.EquivariantCoefficients;
 
New.Exchange.OneSquare--> Lib.SiegelWeil.RallisInner.SharpData;
New.Exchange.OneSquare--> New.Exchange.ExchangeTheorem;
 
New.Exchange.PartnersMatch--> New.Exchange.BlockPartners;
 
New.Exchange.RealPair--> Lib.Weil.MixedModel.RapidSections;
New.Exchange.RealPair--> New.Exchange.LowRankIdentity;
 
New.Exchange.RowLadder--> New.Exchange.OneSquare;
New.Exchange.RowLadder--> New.Exchange.CostOfSquares;
New.Exchange.RowLadder--> New.Exchange.GridMove;
 
New.Exchange.RowsReached--> New.Exchange.SteepParameters;
New.Exchange.RowsReached--> New.Exchange.TriangleArrows;
 
New.Exchange.SquareLawFourier--> New.Exchange.BlockPartners;
New.Exchange.SquareLawFourier--> New.Exchange.DeterminantVectors;
 
New.Exchange.StableSpaces--> New.Exchange.PartnersMatch;
 
New.Exchange.StandardCoefficients--> New.Exchange.ExchangeDifference;
New.Exchange.StandardCoefficients--> Lib.Weil.MixedModel.EquivariantCoefficients;
 
New.Exchange.SteepParameters--> New.DiscreteSeries.RestrictionLemma;
New.Exchange.SteepParameters--> New.Trace.GoodIdempotent;
 
New.Exchange.TriangleArrows--> New.Exchange.OneSquare;
New.Exchange.TriangleArrows--> New.Exchange.CostOfSquares;
 
New.Exchange.TriangleLevelExponent--> New.Exchange.ExchangeTheorem;
New.Exchange.TriangleLevelExponent--> New.Exchange.CharacterLiftNorm;
New.Exchange.TriangleLevelExponent--> New.Rows.LineArithmetic;
New.Exchange.TriangleLevelExponent--> New.Seesaw.PairTensorData;
 
New.Exchange.TriangleNorms--> Lib.Weil.GaussSum.LocalHomUnit;
 
New.Filling.AmplitudeSums--> New.Filling.UnipotentCovolume;
 
New.Filling.BesselSystem--> New.Filling.EichlerFlag;
New.Filling.BesselSystem--> Lib.DiscreteSeries.CuspKernel.BesselSchurBound;
 
New.Filling.BlockBound--> New.RealPlace.OpenCellBound;
New.Filling.BlockBound--> New.Filling.ThinClasses;
 
New.Filling.BoxPartition--> Lib.General.LinearAlgebra.PartnerAlgebra;
New.Filling.BoxPartition--> New.Filling.NearTerms;
 
New.Filling.ColumnCoords--> New.Filling.PoincareSeries;
 
New.Filling.CrudeBoundDefs--> New.Filling.LevelBridge;
 
New.Filling.CrudeEnergy--> New.Filling.BlockBound;
 
New.Filling.DegreeBounds--> New.Seesaw.BesselGeneric;
 
New.Filling.EichlerFlag--> Lib.General.Topology.LocalDefs;
New.Filling.EichlerFlag--> Lib.DiscreteSeries.Bruhat.BigCell;
 
New.Filling.FillingAdmissible--> New.Filling.GlobalToLocal;
New.Filling.FillingAdmissible--> New.Filling.DegreeBounds;
 
New.Filling.FillingData--> New.RealPlace.BandLimits;
New.Filling.FillingData--> New.RealPlace.BesselCut;
New.Filling.FillingData--> New.Exchange.SteepParameters;
New.Filling.FillingData--> New.Filling.ColumnCoords;
New.Filling.FillingData--> New.Rows.LineCoordinates;
 
New.Filling.FillingTheorem--> New.Filling.Moments;
New.Filling.FillingTheorem--> New.Seesaw.UnfoldingStages;
New.Filling.FillingTheorem--> New.Filling.RowDimension;
 
New.Filling.FiniteSystem--> New.Filling.FixedLines;
New.Filling.FiniteSystem--> Lib.SiegelWeil.OneVector.OneVector;
 
New.Filling.FixedLines--> New.Filling.GlobalToLocal;
 
New.Filling.GlobalSieve--> Lib.Adelic.Adeles.FinitePlaceDensity;
New.Filling.GlobalSieve--> New.Filling.NearTerms;
New.Filling.GlobalSieve--> Lib.Adelic.CuspForms.RealConvolution;
 
New.Filling.GlobalToLocal--> New.Filling.GlobalSieve;
New.Filling.GlobalToLocal--> New.Filling.TopFloor;
New.Filling.GlobalToLocal--> New.Filling.AmplitudeSums;
 
New.Filling.GramLiouville--> Lib.General.Algebra.LatticeComplement;
New.Filling.GramLiouville--> New.Filling.LatticeChart;
 
New.Filling.LatticeChart--> New.Filling.CrudeBoundDefs;
 
New.Filling.LevelBridge--> New.Filling.Setup;
 
New.Filling.LinkPairing--> New.Filling.BoxPartition;
 
New.Filling.Moments--> New.Heights.OneDeterminant;
New.Filling.Moments--> New.Trace.BadShare;
New.Filling.Moments--> New.Filling.CrudeEnergy;
New.Filling.Moments--> New.Filling.FiniteSystem;
 
New.Filling.NearTerms--> Lib.Shimura.IntegralModel.NeatLevel;
New.Filling.NearTerms--> New.RealPlace.FrameNorm;
New.Filling.NearTerms--> New.Filling.GramLiouville;
New.Filling.NearTerms--> New.Filling.StableCells;
 
New.Filling.PoincareSeries--> New.DiscreteSeries.BesselExistence;
New.Filling.PoincareSeries--> New.Filling.AmplitudeSums;
New.Filling.PoincareSeries--> New.Seesaw.GradingsOfY;
 
New.Filling.RowDimension--> New.Trace.GoodFormTransfer;
New.Filling.RowDimension--> New.Rows.Separation;
 
New.Filling.SchurTest--> New.Filling.AmplitudeSums;
New.Filling.SchurTest--> New.RealPlace.VolumeKernel;
 
New.Filling.Setup--> New.Filling.BesselSystem;
New.Filling.Setup--> Lib.Adelic.Transference.MassBasic;
 
New.Filling.StableCells--> New.Filling.CrudeBoundDefs;
 
New.Filling.StandardLevel--> New.Filling.EichlerFlag;
New.Filling.StandardLevel--> New.RealPlace.WeightPlancherel;
New.Filling.StandardLevel--> Lib.Adelic.Adeles.FinitePlaceDensity;
 
New.Filling.ThinClasses--> New.Filling.SchurTest;
 
New.Filling.TopFloor--> New.RealPlace.LocalTheorem;
New.Filling.TopFloor--> New.Filling.StandardLevel;
 
New.Filling.UnipotentCovolume--> Lib.General.NumberTheory.FundamentalDomains;
New.Filling.UnipotentCovolume--> New.RealPlace.BesselOrthonormal;
New.Filling.UnipotentCovolume--> New.Filling.BoxPartition;
 
New.Forms.AuxiliaryPair--> Lib.Weil.Lift.Staircase;
New.Forms.AuxiliaryPair--> New.Rows.StackedDeterminants;
 
New.GaloisRep.LabelUniqueness--> Lib.GaloisRep.LocalGlobal.LabelCompatibility;
New.GaloisRep.LabelUniqueness--> New.Selmer.LevelPlacesChosen;
 
New.Heights.Heights--> Lib.CM.Genus.QuadraticZeta;
 
New.Heights.OneDeterminant--> New.Heights.Heights;
 
New.Lift.CokernelKillers--> New.Lift.CupProductBound;
New.Lift.CokernelKillers--> New.Lift.HodgeExpansion;
 
New.Lift.CupProductBound--> Lib.PadicHodge.BlochKato.BlochKato;
 
New.Lift.ExponentLattices--> Lib.PadicHodge.WachGamma.GaloisOnFrames;
 
New.Lift.ExponentTheorems--> Lib.PadicHodge.Crystalline.GoodCriterion;
New.Lift.ExponentTheorems--> New.Lift.SparseThickLetters;
New.Lift.ExponentTheorems--> New.Lift.FewLowJumps;
 
New.Lift.FewLowJumps--> New.Lift.LongGap;
 
New.Lift.HodgeExpansion--> New.Lift.ExponentLattices;
 
New.Lift.LongGap--> New.Lift.CokernelKillers;
 
New.Lift.SparseThickLetters--> New.Lift.LongGap;
 
New.Main--> Statements;
New.Main--> New.Data.DataExist;
New.Main--> New.Endgame.LongForms;
 
New.Patching.OnePrime--> Lib.LocalGL.Iwahori.HeckeOnLineStabiliser;
 
New.Patching.OnePrimeTie--> New.Patching.OnePrime;
New.Patching.OnePrimeTie--> New.Selmer.RibetFirstOrder;
New.Patching.OnePrimeTie--> Lib.GaloisRep.LocalGlobal.TypeFrobenius;
New.Patching.OnePrimeTie--> Lib.LocalGL.TaylorWiles.AuxPlaceOperators;
 
New.RealPlace.BandLimits--> New.RealPlace.ComplexShells;
 
New.RealPlace.BesselCut--> New.DiscreteSeries.BesselExistence;
New.RealPlace.BesselCut--> New.RealPlace.OpenCellBound;
 
New.RealPlace.BesselOrthonormal--> Lib.DiscreteSeries.Bessel.RealMeasures;
New.RealPlace.BesselOrthonormal--> New.RealPlace.CellNeighbourhood;
 
New.RealPlace.CellNeighbourhood--> Lib.DiscreteSeries.Bessel.BesselNormInvariance;
New.RealPlace.CellNeighbourhood--> New.RealPlace.GramSection;
 
New.RealPlace.ComplexGauge--> New.RealPlace.LevelGauge;
New.RealPlace.ComplexGauge--> Lib.DiscreteSeries.Bruhat.ComplexFloorMeasure;
New.RealPlace.ComplexGauge--> New.Filling.StableCells;
New.RealPlace.ComplexGauge--> New.RealPlace.SobolevCell;
 
New.RealPlace.ComplexShells--> New.RealPlace.LocalTheorem;
New.RealPlace.ComplexShells--> New.RealPlace.ComplexGauge;
 
New.RealPlace.FlatCharts--> New.RealPlace.LevelGauge;
 
New.RealPlace.FloorKernels--> Lib.DiscreteSeries.CuspKernel.CircleMean;
New.RealPlace.FloorKernels--> New.RealPlace.FlatCharts;
 
New.RealPlace.FrameNorm--> New.Filling.BesselSystem;
 
New.RealPlace.GramSection--> New.RealPlace.GramSectionBounds;
 
New.RealPlace.GramSectionBounds--> Lib.General.Analysis.HolomorphicIntegral;
New.RealPlace.GramSectionBounds--> New.RealPlace.FrameNorm;
 
New.RealPlace.LevelGauge--> New.RealPlace.Size;
New.RealPlace.LevelGauge--> Lib.DiscreteSeries.Bruhat.BigCell;
 
New.RealPlace.LocalTheorem--> New.RealPlace.WeightPlancherel;
New.RealPlace.LocalTheorem--> New.Filling.BesselSystem;
 
New.RealPlace.OpenCellBound--> New.Filling.StableCells;
New.RealPlace.OpenCellBound--> New.RealPlace.SobolevCell;
 
New.RealPlace.Size--> Lib.DiscreteSeries.Bruhat.FloorGroups;
 
New.RealPlace.SobolevCell--> New.RealPlace.BesselOrthonormal;
 
New.RealPlace.VolumeKernel--> New.Filling.LinkPairing;
 
New.RealPlace.WeightPlancherel--> New.RealPlace.FloorKernels;
 
New.Rows.Carrier--> New.Rows.RealMatching;
New.Rows.Carrier--> New.Exchange.ExchangeTheorem;
 
New.Rows.CartanIntegrality--> New.Rows.MemberOrthogonality;
 
New.Rows.ComparisonForms--> New.Rows.RowVolume;
New.Rows.ComparisonForms--> New.Filling.FillingTheorem;
New.Rows.ComparisonForms--> New.Rows.CartanIntegrality;
 
New.Rows.GluedFormTheta--> New.Curve.KatzDivisibility;
New.Rows.GluedFormTheta--> New.Columns.SizeEstimates;
New.Rows.GluedFormTheta--> New.Rows.MemberKernels;
 
New.Rows.HeckeValueHeight--> New.Rows.MemberOrthogonality;
New.Rows.HeckeValueHeight--> New.Rows.Separation;
 
New.Rows.LiftVolumeHeight--> New.Rows.HeckeValueHeight;
New.Rows.LiftVolumeHeight--> New.Rows.ComparisonForms;
 
New.Rows.LineArithmetic--> New.Columns.SizeEstimates;
New.Rows.LineArithmetic--> New.Selmer.FitTwists;
New.Rows.LineArithmetic--> New.Rows.LineCoordinates;
 
New.Rows.LineCoordinates--> Lib.LocalGL.TraceFormula.TraceComparison;
New.Rows.LineCoordinates--> Lib.Adelic.Hecke.ClassSumBounds;
New.Rows.LineCoordinates--> New.Trace.GoodIdempotent;
New.Rows.LineCoordinates--> New.Rows.MemberKernels;
 
New.Rows.MemberKernels--> New.Seesaw.MovedVacuumComb;
New.Rows.MemberKernels--> New.Forms.AuxiliaryPair;
New.Rows.MemberKernels--> New.Exchange.CrudeModularData;
 
New.Rows.MemberOrthogonality--> Lib.Shimura.ComplexTheta.PeriodVanishing;
New.Rows.MemberOrthogonality--> New.Rows.MonomialCoefficientVector;
 
New.Rows.MonomialCoefficientVector--> New.Rows.GluedFormTheta;
New.Rows.MonomialCoefficientVector--> New.Seesaw.BesselGeneric;
New.Rows.MonomialCoefficientVector--> New.Selmer.RankOneDenominator;
New.Rows.MonomialCoefficientVector--> New.Exchange.RowLadder;
 
New.Rows.NaturalFormNear--> New.Rows.Carrier;
New.Rows.NaturalFormNear--> New.Exchange.GridModuli;
New.Rows.NaturalFormNear--> Lib.Weil.Fock.ReproducingFormula;
New.Rows.NaturalFormNear--> New.Rows.SparseThetaSum;
 
New.Rows.PartnerCut--> Lib.General.LinearAlgebra.BlockMatrices;
 
New.Rows.RealMatching--> New.Rows.StackedDeterminants;
 
New.Rows.RowVolume--> New.Trace.GoodFormTransfer;
 
New.Rows.SemiInvariantNorm--> Lib.Adelic.CuspForms.DeltaForms;
 
New.Rows.Separation--> New.Rows.NaturalFormNear;
New.Rows.Separation--> New.Exchange.AlgebraicPartConjugates;
New.Rows.Separation--> New.Filling.DegreeBounds;
New.Rows.Separation--> New.Rows.MonomialCoefficientVector;
New.Rows.Separation--> New.Selmer.HeckeStableSubspaces;
 
New.Rows.SparseThetaSum--> New.Weil.FockCoeffDecay;
New.Rows.SparseThetaSum--> Lib.DiscreteSeries.Holomorphic.NearMaximum;
 
New.Rows.StackedDeterminants--> New.Rows.SemiInvariantNorm;
New.Rows.StackedDeterminants--> New.Rows.PartnerCut;
New.Rows.StackedDeterminants--> Lib.ClassField.HeckeCharacter.LevelModulus;
 
New.Seesaw.AdmissibleComb--> New.Seesaw.IntegralAway;
 
New.Seesaw.AdmissibleEvaluation--> New.Seesaw.MovedVacuumComb;
New.Seesaw.AdmissibleEvaluation--> New.Seesaw.EdgePair;
New.Seesaw.AdmissibleEvaluation--> New.Seesaw.NamesAtSplitLevel;
 
New.Seesaw.BesselGeneric--> New.Filling.FillingData;
New.Seesaw.BesselGeneric--> New.Seesaw.GoodDatumExists;
 
New.Seesaw.DoubleLiftValue--> New.Seesaw.EdgePair;
New.Seesaw.DoubleLiftValue--> New.Seesaw.IntegralAsCosetSum;
 
New.Seesaw.EdgePair--> Lib.Weil.DualPair.TwoEdgesOnePair;
 
New.Seesaw.EqualLinesOrbit--> New.Seesaw.LatticeAndTorsionDefs;
New.Seesaw.EqualLinesOrbit--> Lib.Weil.Periods.DegreeOfT;
 
New.Seesaw.FramesForY--> New.Seesaw.LatticeAndTorsionDefs;
New.Seesaw.FramesForY--> New.Seesaw.IndexTypes;
 
New.Seesaw.GoodDatumExists--> New.Seesaw.AdmissibleEvaluation;
New.Seesaw.GoodDatumExists--> New.Seesaw.PairTensorData;
 
New.Seesaw.GradingsOfY--> New.Seesaw.DoubleLiftValue;
New.Seesaw.GradingsOfY--> Lib.SiegelWeil.RallisInner.SharpData;
New.Seesaw.GradingsOfY--> New.Exchange.AlgebraicPartDefs;
 
New.Seesaw.IndexTypes--> New.Trace.BadShare;
New.Seesaw.IndexTypes--> New.Data.Weights;
 
New.Seesaw.IntegralAsCosetSum--> Lib.Weil.Periods.UnfoldingStep;
 
New.Seesaw.IntegralAway--> New.Seesaw.LatticeAndTorsionDefs;
New.Seesaw.IntegralAway--> Lib.Adelic.CuspForms.ClassReps;
New.Seesaw.IntegralAway--> Lib.ClassField.HeckeCharacter.SplittingCharOnU1;
New.Seesaw.IntegralAway--> Lib.Weil.DualPair.PairSplitting;
 
New.Seesaw.LatticeAndTorsionDefs--> Lib.CM.Sigma.PadicSeriesDefs;
New.Seesaw.LatticeAndTorsionDefs--> Lib.Weil.Periods.DegreeAndUnipotent;
 
New.Seesaw.LiftCharacters--> New.Curve.JetDivisibility;
New.Seesaw.LiftCharacters--> New.Columns.ChainValuation;
 
New.Seesaw.LinesStep--> New.Seesaw.EdgePair;
New.Seesaw.LinesStep--> Lib.Weil.Periods.UnfoldingStep;
New.Seesaw.LinesStep--> New.Seesaw.EqualLinesOrbit;
 
New.Seesaw.MovedVacuumComb--> New.Seesaw.AdmissibleComb;
 
New.Seesaw.NamesAtSplitLevel--> Lib.Weil.Lift.Staircase;
 
New.Seesaw.PairTensorData--> New.Exchange.SquareLawFourier;
New.Seesaw.PairTensorData--> Lib.GLn.Dual.DualWeights;
New.Seesaw.PairTensorData--> New.Seesaw.GradingsOfY;
New.Seesaw.PairTensorData--> New.Columns.ChainValuation;
New.Seesaw.PairTensorData--> New.Exchange.GridModuli;
 
New.Seesaw.SeesawTheorem--> New.Filling.FillingTheorem;
 
New.Seesaw.StandardLatticeLevel--> New.Seesaw.EqualLinesOrbit;
New.Seesaw.StandardLatticeLevel--> New.Filling.LatticeChart;
 
New.Seesaw.UnfoldingStages--> New.Columns.TwistedHeckeType;
New.Seesaw.UnfoldingStages--> New.Seesaw.StandardLatticeLevel;
New.Seesaw.UnfoldingStages--> New.Trace.LabelRigidity;
New.Seesaw.UnfoldingStages--> New.Filling.FillingAdmissible;
New.Seesaw.UnfoldingStages--> New.Seesaw.LinesStep;
 
New.Selmer.AptTupleDefs--> New.Selmer.DeterminantBound;
New.Selmer.AptTupleDefs--> New.Selmer.LevelPlacesChosen;
 
New.Selmer.AptTuples--> New.Selmer.AptTupleDefs;
 
New.Selmer.BaseLevelOfLabel--> Lib.LocalGL.TaylorWiles.HeckeAlgebra;
New.Selmer.BaseLevelOfLabel--> New.Trace.LabelRigidity;
New.Selmer.BaseLevelOfLabel--> New.Selmer.LabelledColumns;
 
New.Selmer.BlocksAndCocycles--> Lib.ClassField.Places.SelmerDefs;
 
New.Selmer.Corepresentable--> Lib.ClassField.GaloisCohomology.TameCocycles;
 
New.Selmer.CrystallineBound--> New.Selmer.CrystallineRank;
New.Selmer.CrystallineBound--> New.Lift.ExponentTheorems;
 
New.Selmer.CrystallineRank--> New.Selmer.ThickSpacing;
New.Selmer.CrystallineRank--> Lib.ClassField.LocalDuality.CrystallineDuality;
 
New.Selmer.DenominatorBound--> New.Selmer.TrianglePrimes;
New.Selmer.DenominatorBound--> New.Patching.OnePrimeTie;
New.Selmer.DenominatorBound--> New.Selmer.HeckeString;
New.Selmer.DenominatorBound--> New.Selmer.RibetElement;
New.Selmer.DenominatorBound--> New.Selmer.BaseLevelOfLabel;
 
New.Selmer.DeterminantBound--> New.Selmer.BlocksAndCocycles;
New.Selmer.DeterminantBound--> Lib.PadicHodge.WachKisin.HodgeFrame;
New.Selmer.DeterminantBound--> New.Data.Weights;
 
New.Selmer.FitTwists--> New.Heights.Heights;
New.Selmer.FitTwists--> Lib.LocalGL.TraceFormula.ChangingSigns;
New.Selmer.FitTwists--> New.Exchange.AlgebraicPartDefs;
 
New.Selmer.FitTwistsExist--> New.Rows.RowVolume;
New.Selmer.FitTwistsExist--> New.Selmer.TwistForRows;
New.Selmer.FitTwistsExist--> New.Selmer.RowsExist;
New.Selmer.FitTwistsExist--> New.Selmer.DenominatorBound;
 
New.Selmer.HeckeStableSubspaces--> Lib.Adelic.CuspForms.BaseLevel;
New.Selmer.HeckeStableSubspaces--> New.Selmer.AptTuples;
 
New.Selmer.HeckeString--> New.Selmer.HeckeStableSubspaces;
 
New.Selmer.LabelledColumns--> Lib.GaloisRep.LocalGlobal.LabelCompatibility;
New.Selmer.LabelledColumns--> New.Selmer.ValueFamilies;
New.Selmer.LabelledColumns--> New.Selmer.HeckeStableSubspaces;
 
New.Selmer.LevelPlacesChosen--> Lib.GaloisRep.Main.AvatarCompatibility;
New.Selmer.LevelPlacesChosen--> New.Exchange.TriangleLevelExponent;
 
New.Selmer.LinePointPowers--> New.Selmer.Corepresentable;
 
New.Selmer.OnePlaceDefect--> New.Selmer.CrystallineBound;
 
New.Selmer.RankOneDenominator--> New.Selmer.LevelPlacesChosen;
 
New.Selmer.ReciprocityLaw--> Lib.Cyclotomic.OddSha.OddShaBound;
New.Selmer.ReciprocityLaw--> New.Selmer.TiltingLemma;
 
New.Selmer.RibetCramer--> Lib.General.LinearAlgebra.PartialDerivComm;
 
New.Selmer.RibetElement--> New.Selmer.LabelledColumns;
New.Selmer.RibetElement--> New.Selmer.OnePlaceDefect;
New.Selmer.RibetElement--> New.Selmer.RowBalanced;
New.Selmer.RibetElement--> New.Selmer.TateTwistSteps;
New.Selmer.RibetElement--> Lib.Cyclotomic.OddSha.OddShaBound;
 
New.Selmer.RibetFirstOrder--> New.Selmer.RibetCramer;
New.Selmer.RibetFirstOrder--> New.Selmer.BlocksAndCocycles;
New.Selmer.RibetFirstOrder--> Lib.General.Algebra.BlockFittingBound;
 
New.Selmer.RootsOfUnityPoints--> Lib.General.NumberTheory.Valuation;
 
New.Selmer.RowBalanced--> New.Selmer.ValueFamilies;
New.Selmer.RowBalanced--> New.Lift.ExponentTheorems;
New.Selmer.RowBalanced--> New.Selmer.CrystallineRank;
New.Selmer.RowBalanced--> New.Selmer.TwistTheorem;
 
New.Selmer.RowsExist--> New.Filling.RowDimension;
New.Selmer.RowsExist--> New.Selmer.LabelledColumns;
 
New.Selmer.TateTwistSteps--> New.Selmer.CrystallineRank;
New.Selmer.TateTwistSteps--> New.Selmer.RibetFirstOrder;
New.Selmer.TateTwistSteps--> New.Selmer.TiltingLemma;
 
New.Selmer.ThickSpacing--> New.Selmer.DeterminantBound;
 
New.Selmer.TiltingLemma--> New.Selmer.LinePointPowers;
 
New.Selmer.TrianglePrimes--> New.Selmer.ReciprocityLaw;
New.Selmer.TrianglePrimes--> Lib.Adelic.CuspForms.BaseLevel;
 
New.Selmer.TwistForRows--> New.Selmer.RowBalanced;
 
New.Selmer.TwistTheorem--> New.Selmer.RootsOfUnityPoints;
New.Selmer.TwistTheorem--> Lib.GaloisRep.WeightCongruence.WeightCongruence;
New.Selmer.TwistTheorem--> New.Selmer.TiltingLemma;
 
New.Selmer.ValueFamilies--> New.Selmer.Corepresentable;
New.Selmer.ValueFamilies--> New.Rows.Carrier;
New.Selmer.ValueFamilies--> New.Selmer.AptTuples;
 
New.SiegelWeil.AuxPairVanishing--> New.Exchange.AlgebraicPartDefs;
 
New.SiegelWeil.DescentsVanishPlanes--> New.SiegelWeil.AuxPairVanishing;
 
New.Trace.BadShare--> Lib.General.Groups.CentralConvolution;
 
New.Trace.GoodFormTransfer--> New.Trace.LabelRigidity;
 
New.Trace.GoodIdempotent--> New.Seesaw.FramesForY;
New.Trace.GoodIdempotent--> New.Exchange.GridParameters;
New.Trace.GoodIdempotent--> New.Columns.ColumnDefs;
 
New.Trace.LabelRigidity--> New.GaloisRep.LabelUniqueness;
New.Trace.LabelRigidity--> New.Exchange.ChainNorms;
 
New.TwistedHecke.ClassMeans--> New.TwistedHecke.DeepFormCost;
 
New.TwistedHecke.Counting--> New.TwistedHecke.InterlacingCone;
New.TwistedHecke.Counting--> New.TwistedHecke.FrobeniusFactors;
New.TwistedHecke.Counting--> Lib.LocalGL.Green.CuspidalAtScalars;
 
New.TwistedHecke.DeepFormCost--> New.TwistedHecke.TwistingData;
 
New.TwistedHecke.ElementaryDivisors--> New.Core.ModuleIndex;
New.TwistedHecke.ElementaryDivisors--> New.TwistedHecke.Counting;
 
New.TwistedHecke.FrobeniusFactors--> New.TwistedHecke.RootLemma;
 
New.TwistedHecke.InterlacingCone--> Lib.General.LinearAlgebra.HaarUnique;
 
New.TwistedHecke.RootLemma--> New.TwistedHecke.ClassMeans;
 
New.TwistedHecke.TwistingData--> Lib.General.Algebra.ZerosCostDegree;
 
New.Weil.FockCoeffDecay--> Lib.Weil.Fock.OscillatorPair;
 
Statements--> Mathlib;
 
```
